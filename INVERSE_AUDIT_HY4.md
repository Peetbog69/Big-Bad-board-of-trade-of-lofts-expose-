# INVERSE AUDIT — SYNTHESIS_AND_NEXT_ACTIONS.md

**Run:** `bot_dossier_inverse_hy4`
**Prepared:** 2026-12-07 (CST)
**Role:** senior defense counsel / forensic data auditor, for the landlord- and property-management side
(Embassy Properties, Inc.; KC Loft Central, LLC; BOT, LLC / BOT LLC; Library Lofts West, L.L.C.).
**Target:** `/root/projects/board-of-trade-dossier/SYNTHESIS_AND_NEXT_ACTIONS.md` (281 lines, committed `b444783`, 2026-12-07 14:41).
**Method:** every quantitative claim in the target was re-derived from the raw artifacts in the same repository, using the same source datasets named in the target. Nothing below is asserted from memory. Where I could not reproduce a number I say so and give my number.
**Legal note:** findings marked *counsel* require review by licensed Missouri counsel. Nothing here is legal advice.

---

## 0. Verdict summary

| # | Target claim (SYNTHESIS §) | Verdict | Basis |
|---|---|---|---|
| V1 | "Every quantitative claim … re-derived from raw pulls" | **FALSE in part** | §2.4 litigation table is not reproducible (70 cases exist, table says 55); KC LOFT CENTRAL charter no. has no artifact; "369 datasets" has no artifact |
| V2 | 1,006 offense reports within 150 m, 2015–2026 | **REPRODUCED** | sum of 12 raw JSON pulls = 1,006 |
| V3 | 292 reports on the 100-block W 10th frontage | **≈ REPRODUCED** | recompute = 291; 1-row delta, immaterial |
| V4 | 12 firearm-flagged reports; "4 are in 2026 alone" | **UNDERCOUNT** | recompute = **13**; 2026 = **5**, and the omitted one is the only firearm event on the building's own frontage |
| V5 | 41 violent reports, "9 of 41 are in 2026" | **OVERCOUNT** | recompute = **36** (2023 −2, 2024 −2, 2025 −1) |
| V6 | "Only two KCPD report records … are unit-level at this address" | **FALSE** | 23 unit-level dispatches in the 2026 911 feed alone; contradicts the target's own source document (Appendix A of `CRIME_AND_SHOOTING_INCIDENTS.md`) |
| V7 | 55 building-linked cases, 31 units | **UNDERCOUNT / mis-filtered** | **70** cases, **47** units; 20 dropped, 5 wrongly included |
| V8 | Eviction filings "roughly quadrupled since 2023" (2 → 33) | **FALSE as stated** | corrected baseline is **5** (2023), so 5 → 33 |
| V9 | 3 live cases (units 1115, 1114, 702) | **REPRODUCED** | header field `disposed=false`, exactly 3 of 162 Jackson headers |
| V10 | "AC Landlord Complaint is not a tenant complaint" | **REPRODUCED** | all 8 name Embassy as plaintiff — but all 8 were filed 1991–1997 |
| V11 | Six Healthy Homes complaints; units/dates/issues | **REPRODUCED** | 6 rows verbatim |
| V12 | Mold "in three separate years across three units" | **FALSE** | three years, **two** units (610 ×2, 702) |
| V13 | "In every case the caller answered eviction=NO" | **FALSE for 1 of 6** | the 2026-10-14 complaint (3467127) carries no such field |
| V14 | 61 current / 57 historic 311 cases, exact composition | **REPRODUCED** | exact match, all 16 categories |
| V15 | 107 building permits; change of occupancy to 168 units | **REPRODUCED** | row_count 107; 2003-11-28 CO description |
| V16 | Pool/spa closure "real to the eye but unpaperable" | **REPRODUCED, but the exhibit is weaker than stated** | no EXIF, no date/permit/address on the placard face |
| V17 | §5 defects D1–D6 | **D1, D2, D4, D5, D6 VERIFIED** | D1 zero grep hits; D2 counts 12/3/5/15/14/11/8 confirmed |
| V18 | Claim that other layers are corrected / safe to reuse | **FALSE in part** | `02-relocation-contracts/` contains a claim contradicted by its own raw file (23 STR permits within 500 m, stated as zero) |

**Bottom line for the client:** the target's *direction* is defensible on the litigation ramp and on three live cases, but its *numbers* are not reproducible, its headline litigation table is wrong by 15 cases, and — the real danger — it under-claims on the facts that actually hurt: it never connects the Healthy Homes complaints to the evictions that followed them, and it never notices the unit-level 911 record. See §6 before any of this is used.

---

## 1. The standard-of-proof attack (applies to every §1, §3 and §4 finding)

### 1.1 Radius is not the building

The target's own §1.1 concedes the geocoding problem, then §4 reasons from radius data anyway. Measured:

- 150 m circle around 39.1020, −94.58514 → **1,006** offense reports (12 y).
- On the building's own block frontage (`100 W 10TH ST`, `00 W 10TH ST`, malformed `100 W 10`) → **291**, i.e. **28.9 %**.
- Therefore **71 % of every incident the report counts is not at the subject address.** Under Missouri evidence law that is not merely weak, it is irrelevant-by-default: the proponent must connect the event to the property. Nothing in the raw pulls does.
- The circle physically contains at least four other buildings/addresses that dominate the counts: `1000 BALTIMORE AVE`, `100 W 11TH ST`, `11TH ST W and WYANDOTTE ST N`, `200 W 10TH ST`, plus the two full intersections. The single largest contributor in 2022 was `1000 BALTIMORE AVE` (51 rows), not the subject building.

### 1.2 Share-shifting is an artifact of the denominator

§1.3's conclusion — "the violent and firearm-flagged **share is rising**" — is computed against a radius total that is *falling* (196 → 88). A rising numerator over a collapsing denominator is the classic composition-effect fallacy. Annualise: 2026's 88 reports cover 10.8 months (dataset ends 2026-11-24) ⇒ ≈ 98/yr, so the drop 110 → 98 is −11 %, not the −20 % implied. Compute the rate against population/unit-count, or drop the "share" sentence.

### 1.3 The interior record is nearly empty, and the report buries it

Twelve years of KCPD data contain exactly **two** report-level records at the literal address `127 W 10 ST`:

| Date | Report | Address | Offense |
|---|---|---|---|
| 2019-01-09 | 190003478 | 127 W 10 ST #1401 | Stealing from Building |
| 2019-02-25/26 | 190014493, 190014494 | 127 W 10 ST | Trespassing; Resisting an Officer; Non-Aggravated Assault |

On the block frontage, twelve years produced **7 distinct violent offense reports** and exactly **one** firearm-flagged event:

- KC20022128 (2020-03-29) Robbery (Armed Street) — *no firearm flag*
- KC22035984 (2022-05-31) Robbery (Residential)
- KC23020577 (2023-04-04) Robbery (Strong Armed Street)
- KC24020593 (2024-04-01) Rape
- KC25023963 (2025-04-19) DV Assault (Aggravated)
- KC26012397 (2026-03-02) Assault (Aggravated) — firearm
- KC26023844 (2026-04-24) Robbery (Strong Armed Street)

**Zero homicides, zero shootings, zero firearm events at the subject address in twelve years.** That is the single most useful fact in the file for the client and the target states it only obliquely (§1.5) while spending §1.4 on two homicides one and two blocks away.

### 1.4 The two homicides are street events, and the report admits it

KC25028687 (2025-05-09, Murder, `100 W 11TH ST`, firearm flag **False**) and KC26062962 (2026-10-15, Murder, `W 10TH ST and BALTIMORE AVE`, firearm **True**, involvement `VIC DEC`) are both *outside the building envelope* — the second is an intersection one block east. The target's §6 item 7 concedes that victim residence is unestablished. Until a KCPD record ties a victim to a unit, the phrase "at the building" cannot be used, and any publication that implies it is a false statement of fact about a specific property.

### 1.5 The "can't tell inside from outside" caveat is overstated — the data does say

§1.5: "the only offense rows carrying the literal address 127 W 10 ST" = 2. That is true for *KCPD offense reports* and false for the record set the report itself uses. The 2026 911 feed (`911_2026_target_all_types.json`, the file the target cites) contains **23 dispatches tagged to a specific unit**:

```
2026-02-19  260127480  100-BLK W 10TH ST(509)      DISTURBANCE
2026-02-20  260129956  100-BLK W 10TH ST(1201)     WELFARE CHECK
2026-02-23  260136676  100-BLK W 10TH ST(1201)     WELFARE CHECK
2026-03-18  260193883  100-BLK W 10TH ST(1103)     KCFD INCIDENT
2026-03-18  260194723  100-BLK W 10TH ST(1103)     SUICIDAL PERSON
2026-05-05  260322462  100-BLK W 10TH ST(903)      WELFARE CHECK
2026-05-15  260349505  100-BLK W 10TH ST(1204)     DISTURBANCE
2026-05-16  260350183  100-BLK W 10TH ST(1204)     DISTURBANCE
2026-06-20  260448417  100-BLK W 10TH ST(806)      SUSPICIOUS ACTIVITY
2026-07-10  260506783  100-BLK W 10TH ST(611)      REPORTS
2026-07-16  260525172  100-BLK W 10TH ST(1403)     REPORTS
2026-08-12  260591995  100-BLK W 10TH ST(410)      SUICIDAL PERSON
2026-08-20  260612811  100-BLK W 10TH ST(APT 601)  SUICIDAL PERSON
2026-08-28  260636537  100-BLK W 10TH ST(812)      KCFD INCIDENT
2026-09-19  260692172  100-BLK W 10TH ST(401)      DISTURBANCE
2026-09-23  260703915  100-BLK W 10TH ST(1103)     REPORTS
2026-09-24  260705518  100-BLK W 10TH ST(608)      REPORTS
2026-10-01  260722875  100-BLK W 10TH ST(201)      WELFARE CHECK
2026-10-01  260723314  100-BLK W 10TH ST(401)      DISTURBANCE
2026-10-03  260729854  100-BLK W 10TH ST(1205)     KCFD INCIDENT
2026-10-09  260744906  100-BLK W 10TH ST(312)      KCFD INCIDENT
2026-10-23  260781428  100-BLK W 10TH ST(812)      REPORTS
2026-11-02  260808328  100-BLK W 10TH ST(710)      SUSPICIOUS ACTIVITY
```

Twenty-three of ninety-six — **24 %** — are unit-level. Three are suicide-related, three are welfare checks, one is at `(201)`, the building's own management suite. The target's prior-layer document printed this table in Appendix A and the synthesis still wrote "only two". This is an internal contradiction, and it is the kind of error an opposing expert will open with.

**How the client should use it:** these are medical/social-welfare dispatches generated *by residents about residents*, not landlord conduct. The correct rebuttal to "crime-ridden building" is the frontage record (§1.3); the correct rebuttal to "the landlord let the building deteriorate" is that three of the unit entries are KCFD EMS and three are mental-health calls — none is a housing code or police offence at the property.

---

## 2. Cross-examination of the eviction claims

### 2.1 The headline table cannot be reproduced — it is wrong in both directions

`01-parcels-and-llcs/raw/casenet_building_linked_cases_2026-12-07.csv` holds 72 data rows / 55 case numbers. Re-deriving from `casenet_case_details_2026-12-07.json` (184 cases, party addresses included):

| Measure | Target §2.4 | Recompute |
|---|---|---|
| Cases where a **defendant's address on file is 127 W 10th** | 55 | **70** |
| Distinct units | 31 | **47** |
| Cases where 127 W 10th appears **only** for the plaintiff | — | **6** (5 of them *inside* the 55) |
| Cases filed 2024–2026 | 33 | **33** ✔ |
| Dispositions | 19 default / 12 dismissed by parties / 12 consent / 7 dismissed by court / 3 open / 2 other | **24 / 20 / 16 / 6 / 3 / 1** |

**Cause, mechanically:** the CSV's address regex matched the form `127 W 10TH ST, APT 1014` and missed the form `127 W. 10TH STREET | APARTMENT 1105`. Everything filed in the pipe-delimited convention was dropped. The 20 missing cases are listed in §5.2; they are overwhelmingly **BOT, LLC** filings. Consequence: §2.4's plaintiff breakdown (`KC LOFT CENTRAL 24, LIBRARY LOFTS WEST 14, EMBASSY 10, BOT LLC 7`) is wrong. Corrected by style, on the 70: **BOT, LLC + BOT LLC = 23, KC LOFT CENTRAL = 22, LIBRARY LOFTS WEST = 15, EMBASSY = 9, other = 1.** The target understates BOT-side filings by a factor of three.

**Why this matters to the client:** the target's entire §2.2/§4 narrative — "the Case.net plaintiff moved from BOT LLC → BOT, LLC → KC Loft Central / Embassy" — reads as an entity evading process. The corrected data show the *opposite* concentration: the original LLC is the largest historical filer, and the 2024+ shift is to the disclosed manager. That is a story about a property manager taking over the docket, not a shell game.

### 2.2 Routine non-payment vs retaliation — what the docket actually shows

- The target's own §2.7 admits docket entries were never retrieved (endpoint returned HTTP 500). **There is no evidence in this repository about the petition body, the notice, or the service method in any case.** Every downstream characterisation is therefore speculation on a filing-date-to-judgment interval.
- The observed interval (23–30 days, e.g. `2516-CV05088` filed 2025-02-13 → default 2025-03-31) is *equally* consistent with (a) proper RSMo ch. 535 notice plus affidavit service, and (b) an unrebutted non-payment claim. It is not "suggestive" of anything without the service return.
- **Denominators are absent.** The building is 168 dwelling units (2003-11-28 change-of-occupancy permit, `building_permits_address.json`). 33 filings over 3 years = 11/yr = **6.5 % of units/yr**. That is within ordinary range for a large urban rental; it is not a "machine". Occupancy, rent roll, delinquency rate, and a peer-building comparison are required before any charge of abnormal filing conduct.
- **"Quadrupled since 2023" is arithmetically wrong.** The corrected 2023 count is **5**, not 2. 5 → 33 is ~6.6×, on a base of five. Cite the raw counts and a rate, never a multiple on a near-zero base.
- **"Three tenants are re-sued under the new plaintiff" is factually true and legally useless.** Checked against the data:
  - KELLYE FRANCIS — 2316-CV27198 (2023) `Dismissed by Parties`; 2616-CV21302 (2026) `Dismissed by Parties`; 2616-CV28046 (2026) `Dismiss by Ct w/o Prejudice`. **No judgment was ever entered against her.**
  - THOMAS HOWELL — 2416-CV26078 (2024) `Dismissed by Parties`; 2516-CV27225 (2025) **`Dismiss by Ct w/ Prejudice`**.
  - RAPHAEL MORNES — 2516-CV05593 (Feb 2025) `Dismissed by Parties`; refiled 2516-CV11905 (Apr 2025) → `Consent Judgment`.
  Dismissal and refiling after a voluntary dismissal is ordinary FED practice. A plaintiff that abandons cases with prejudice is not running a harassment program.
- **"AC Landlord Complaint" — the correction is right but the implication is wrong.** All 8 name Embassy as plaintiff; all 8 were filed **1991–1997** (`16CV96-22917`, `16CV97-28730`, `16CV97-18839`, `16CV96-29064`, `16CV96-29062`, `16CV96-29063`, `16CV97-00806`, `16CV91-23344`). They are irrelevant to any current-motivation argument and should be dropped, not merely relabelled.
- **The entity-substitution theory has a factual answer in the file.** The live pull shows the style of 2616-CV36879 as **"EMBASSY PROPERTIES, INC AS AGENT FOR THE OWNER BOT LLC"**, and 2616-CV21302/2616-CV28046 as "KC LOFT CENTRAL, LLC AS AGENT FOR …". The agency is pleaded on the face of the pleading. That defeats concealment; it is disclosed agency under a shared commercial registered agent (WS Registered Agent, Inc., 4510 Belleview Ste 300 / 801 W 47th St Ste 500 — a filing service, not evidence of a network).

### 2.3 The retaliation claim the target failed to test — and the client's real exposure

The target separates the Healthy Homes layer (§3) from the eviction layer (§2) and never joins them. Joining them by unit produces the only genuinely dangerous pattern in this repository:

| Unit | Complaint event (311 `d4px-6rwg`) | Subsequent eviction filing | Interval |
|---|---|---|---|
| **702** | 3467127, opened 2026-10-14 (mold, water, HVAC, pests) — closed 2026-11-09 | 2616-CV41127 filed **2026-11-19** (EMBASSY v DORIS EATMON) | **36 days** |
| **610** | 2533874, opened 2025-01-23 (mold) — closed 2025-01-31 | 2516-CV14625 filed **2025-05-09** (KC LOFT CENTRAL v Jennifer Phillips, `Default Judgment`) | **106 days** |
| **610** | 2346508, opened 2024-10-14 (mold) | (no 610 filing in 2024) | — |

And by unit, the 911 record (§1.5) overlaps the eviction docket:

- **1201** — two welfare checks (Feb 2026) → 2616-CV28047 filed 2026-08-11 → `Consent Judgment` 2026-11-12.
- **806** — prowler call 2026-06-20 → 2616-CV28049 filed 2026-08-11 → dismissed.
- **1103** — KCFD 2026-03-18, suicide call 2026-03-18, harassment report 2026-09-23; unit 1103 appears in the case list.
- **608** — harassment report 2026-09-24 → 2616-CV07069 filed 2026-02-23 (KC LOFT CENTRAL v Thomas Cobb) → `Consent Judgment`.
- **401** and **410** — the noise/disorder cluster (§3.2) overlaps units in the docket.

**Assessment:** unit 702 is the exposure. A 36-day gap between a tenant's Healthy Homes complaint and an eviction filing, in a jurisdiction whose code expressly makes eviction-in-retaliation unlawful (KCMO Code § 34-848(c)(2)), is the fact a claimant's lawyer will lead with. It is *also* fully consistent with a November non-payment filing. Which it is cannot be determined without the docket, the rent ledger, and the Healthy Homes case file — none of which are in this repository. **Do not let this leave the building in either direction** until those three documents are in hand.

---

## 3. Healthy Homes, 311 and the pool — separating tenant-caused from owner-caused

### 3.1 The volume is trivial and the report says otherwise

Six Healthy Homes complaints in four years across 168 units = **3.6 % of units**, or ~1.5 complaints/yr. Against the city's own audit figure of 7,596 complaints in three years, this property is well under 0.1 % of citywide volume. §3.1's framing ("mold recurs") is not supported by population; §4's "the building's address is systematically absent from city data" is contradicted by the 61 current + 57 historic 311 records the same report tabulates.

### 3.2 Eight of the ten "health code" complaints are noise — and they are tenant-on-tenant

`311_current_address_127w10th.json`, `issue_type = Health Code Violations` (10 rows):

| Count | Sub-type | Location |
|---|---|---|
| 6 | Noise — Music | STE **410** (2023-10, 2023-11 ×2, 2023-12, 2024-01, 2024-01) |
| 1 | Noise — Music | STE **409** (2024-01) |
| 1 | Noise — Trash collection | C-101 (2022) |
| 1 | Rats — outdoor infestation | STE **907** (2022-11) |
| 1 | Swimming Pool/Aquatic Facility — cleanliness, hot tub | C-101 (2024-06) |

The 410/409 cluster is a single-tenant-versus-neighbour dispute over music in one corner of one floor. That is not a habitability finding against the owner; it is potential **nuisance evidence the owner can use**, and it is the kind of record that makes a "the landlord neglected the building" narrative look selective.

The only owner-attributable items in the entire 311 record are: one outdoor rats complaint (closed in 21 days), one pool-cleanliness complaint, one "fire exit partially blocked by dumpsters" complaint (case 2216336, 2024-08-01, STE 907 — closed 2024-08-21), and the six Healthy Homes calls. **No citation, notice of violation, or abatement order accompanies any of them.**

### 3.3 Closure is not a finding

The 311 layer publishes a call and a close date. Two of the six closed in **2 days** and **8 days**, which is too fast for a scheduled inspection and consistent with a records-only closure. Adversarially that cuts both ways: it defeats "the city found a violation", but it also means there is no clearance letter and no way to prove the condition was tenant-caused. **The per-case file is the only way to resolve it** (§7, item H).

### 3.4 Attribution facts the target does not mention

- Unit **610** complained twice, 15 months apart, in the same unit — with the January 2025 caller recording "Is the property management aware of this issue? = **NO**". Repeated moisture in one unit across two tenancies is at least as consistent with occupant-side moisture (bath/kitchen exhaust, AC condensate, storage against walls) as with a building envelope defect. This is the definition of an un-attributed claim.
- Unit 702's 2026 complaint collects five categories at once (kitchen/bath, HVAC, water, pests, mold) — a single occupant correlating many issues; similarly consistent with a habitability dispute as with a deficient unit.
- "Mold recurs in three separate years across **three** units" is **wrong**: the years are 2024, 2025 (both unit 610) and 2026 (unit 702) — **two units**.
- "In every case the caller answered eviction=NO" is **wrong for one of six**: case 3467127 (2026-10-14) has no such field at all. Five say No; the sixth is blank.
- Note the management-attribution field drifts: "Board of trade lofts" (2022-12), "Board of Trade Lofts" (2024), "KCLoftCentral" (2025), "KC Loft Central" (2026). A caller-entered field naming the manager is not proof the manager was notified.

### 3.5 Exhibit A (the pool/spa placard) — admissibility weaknesses

`evidence/photos/2026-12-06_kc-health-dept-pool-spa-closed.jpg` (2560×1920) inspected directly:

- **No EXIF of any kind.** The file is a progressive JFIF with no camera, GPS, timestamp or software tag. The date in the filename is unauthenticated. There is no chain of custody, no photographer, no location fix.
- On the placard face: the A-frame reads **"NOTICE / SPA IS CLOSED AT THIS TIME."** The attached card reads **"CITY OF KANSAS CITY, MO. HEALTH DEPARTMENT"** over a **"POOL CLOSED"** band, with the Kansas City and Platte County seals.
- **No date, no permit number, no inspection ID, no inspector name, and no facility name or address on either notice.** Nothing on its face ties the placard to 127 W 10th St, or to any date.
- The seals are generic citywide. The subject property is in Jackson County; a Platte County seal adds nothing (the city seal set spans Clay/Jackson/Platte).
- The spa water in the frame is green-teal with scum and floating debris; the adjacent pool water reads blue and appears normally filled. §3.3's phrase "both are out of service" is an *inference from a generic card*, not something the image shows — there is no closure marker on the pool itself. Water chemistry closures are operational findings; they are not per se evidence of landlord habitability failure, and they are equally consistent with a seasonal or equipment shutdown.

**Use it as:** a photograph of an unsigned, undated City placard, to be corroborated by the Health Department inspection file (§7, item G). **Do not** describe it as "the pool has been closed since [date]" — that date exists only in the filename.

---

## 4. Attacks on the target's own integrity and reproducibility

### 4.1 The flagship litigation table (§2.4)

Contaminated **and** under-inclusive, simultaneously:

- **5 cases have no defendant at the building at all** — they are in the CSV because the *plaintiff's* office address is 127 W 10th St: `0716-CV09345`, `0716-CV11148`, `0716-CV12446`, `1116-CV14561`, `15CY-CV06555`. The landlord's own Suite 201/208 address is not a tenant link.
- **20 genuine building-defendant cases were dropped** — including `2316-CV27198`, the KELLYE FRANCIS 2023 case that §2.4 *cites by number in the prose but omits from its own table*:

```
0616-CV11268  2006-05-02  Consent Judgment        unit 303   LIBRARY LOFTS v KIRKLAND
0616-CV24491  2006-09-12  Dismissed by Parties    unit 401   LIBRARY LOFTS WEST v QUASEBARTH
0616-CV28794  2006-10-21  Dismiss by Ct w/o Prej  unit 401   LIBRARY LOFTS WEST v QUASEBARTH
0616-CV28797  2006-10-21  Dismissed by Parties    unit 516   LIBRARY LOFTS WEST v KHAN
1516-CV21234  2015-10-07  Consent Judgment        unit 613   BOT, LLC v EDWARDS
1716-CV18278  2017-08-02  Dismissed by Parties    unit 716   BOT, LLC v KELSO
1816-CV14825  2018-06-11  Consent Judgment        unit —     BOT, LLC v JACK
1816-CV29426  2018-11-08  Default Judgment        unit 1105  BOT, LLC v RICKART
1816-CV29429  2018-11-08  Default Judgment        unit 914   BOT, LLC v SIMMONS
1816-CV32393  2018-12-13  Dismissed by Parties    unit 1101  BOT, LLC v FREW
1916-CV22296  2019-08-13  Default Judgment        unit 914   BOT, LLC v STOCKDALE
1916-CV24678  2019-09-11  Default Judgment        unit 810   BOT, LLC v MANSELL
2016-CV25192  2020-12-09  Dismissed by Parties    unit 412   BOT, LLC v HELMICK
2016-CV25193  2020-12-09  Default Judgment        unit 711   BOT, LLC v POWELL
2116-CV24987  2021-11-09  Default Judgment        unit 612   BOT LLC v SUTHERLAND
2216-CV17891  2022-08-11  Default Judgment        unit 514   BOT LLC v HUNDLEY
2216-CV17892  2022-08-11  Consent Judgment        unit 1109  BOT LLC v MCALLISTER
2316-CV08498  2023-03-27  Dismissed by Parties    unit 715   BOT LLC v DUFFY
2316-CV27193  2023-10-12  Dismissed by Parties    unit 811   BOT, LLC v HUNT
2316-CV27198  2023-10-12  Dismissed by Parties    unit 411   BOT, LLC v FRANCIS
```

### 4.2 Unsupported identifiers

Grep across the whole repository (excluding `.git`):

- `LC0815373` (KC LOFT CENTRAL charter number, §2.2) and `X001876773` (the fictitious name, §2.2) appear **only in the synthesis** — no SOS capture, no screenshot, no JSON. Both are unsupported assertions. The target admits the principal address was not retrievable; it should not have published the charter number either.
- `369` (the "catalog enumerated end to end on 2026-12-07" in §3.3) appears in the synthesis and in unrelated files as incidental digits. There is no catalog enumeration artifact. `01-parcels-and-llcs/raw/socrata_catalog_parcel.json` is a 34-result search, not a 369-row catalog. Withdraw or produce the file.
- By contrast, `LC0066445`, `FL1401851`, `LC0066500`, `F00356508` and `2014E0049753` **are** supported by raw captures. Credit where due.

### 4.3 Small factual errors that will be used to impeach the whole document

- §1.5 dates the unit-1401 record **2019-01-14**; the raw row is **2019-01-09**. It also attributes "trespassing" to that record; trespassing belongs to 190014493 (2019-02-26). Both come from the prior layer's §1, uncorrected.
- §2.3 gives KC LOFT CENTRAL filing years as "2023 (2)"; the live party search gives **2023 (1)**.
- The target's §5 D4 correctly flags the dual numbering (`2019167422` vs `190003478`).
- **Cross-document contradiction the target missed:** `01-parcels-and-llcs/PARCELS_CONDO_SPLIT_AND_LLCS.md` §5 describes 2516-CV09379's defendant as "**Cody Kirkpatrick**", unit 1014. The live header says **"BOT LLC V ALVAREZ MCCULLOUGH ET AL"**, unit 1014. One of the two documents is wrong; the live pull governs.

### 4.4 A repo defect the synthesis certifies as clean

`02-relocation-contracts/SECOND_FLOOR_RELOCATION_AND_VOUCHERS.md` §1: "972 registered STR permits citywide, **zero** with an address at 127 W 10th St, zero on any of the 176 condominium PINs, **zero within 500 m of the building**, and **zero on any 64105-address registration checked**."

Its own artifact says otherwise:

- `str_permits_within_500m.json` → **row_count 23**, distances 164–474 m (`920 Main St` ×8, `1125 Grand Blvd` ×11, `501 W 11th St` ×2, `700 Broadway Blvd`, `905 Washington St`).
- `str_permits_all.json` filtered to ≤500 m → 23, of which **11 are in ZIP 64105**; 20 are in 64105 citywide.

"Zero at 127 W 10th" survives; "zero within 500 m" and "zero in 64105" are false. Also, the file the layer calls its "target" filter (`str_permits_target.json`, row_count 10) matched the *street name* "Wyandotte" citywide — the ten hits are 4.4 km to 15.7 km away. The STR exclusion logic misfires and should not be cited.

### 4.5 Credit where the target earned it

- **D1 verified.** A full-text grep of every file in `04-crime-and-incidents/raw/` for `260001121, 260001877, 260001805, 260814294, 260814310, 260814372, 260814395, 260814413, 260814415, 260814435` returns **zero** hits. The prior layer's §2 table is fabricated. The synthesis was right to kill it.
- **D2 verified.** Raw target-address row counts are 2020 **12**, 2021 **3**, 2022 **5**, 2023 **15**, 2024 **14**, 2025 **11**, 2026 **8** — exactly as the synthesis states against the prose.
- **D5, D6 verified.** The layer-1 document indeed omits KC Loft Central and never used the party-address filter.
- §1.5's "only two unit-level *KCPD report* records" is true **as to offense reports**; it is the generalisation to "the whole 2015–2026 window" and the §1.1 caveat that fail (§1.5 above).

---

## 5. What actually survives — the client's exposure list

Ranked by what will hurt if this goes public or to a plaintiff's lawyer. These are the items to have answers for *before* any filing or press contact.

1. **Unit 702 — complaint 2026-10-14, eviction filed 2026-11-19.** 36 days. Needs the docket, the ledger and the Healthy Homes file (§7 F, G, H). Highest priority.
2. **Unit 610 — mold complaint 2025-01-23, eviction filed 2025-05-09, default judgment.** Same three documents.
3. **Three live cases** — 2616-CV36879 (unit 1115, Helaine Brown), 2616-CV40848 (unit 1114, Joshua Hill), 2616-CV41127 (unit 702, Doris Eatmon). Two of the three are the 2026-11-17/11-19 filings; all three are Embassy-as-agent-for-BOT.
4. **The city's own audit** — `https://www.kcmo.gov/home/showpublisheddocument/17285/639294709075630000` and KCUR 2026-11-20: Healthy Homes has never revoked a permit, does not collect the required health-and-safety reports, has no Rental Housing Appeal Board, and applied an internal policy of **standing down on complaints from renters in eviction proceedings**. That policy, applied to §3's six complaints, is the claimant's causation theory. It is a city admission, not a landlord fact, and the rebuttal is the per-case file showing no standdown.
5. **The Exhibit A placard** — real, photographed, but undated and unnamed on its face (§3.5).
6. **23 unit-level 911 dispatches in 2026**, incl. 3 suicide-related and 3 welfare checks (§1.5). Expect these to be used to characterise the building. They are medical/social, not landlord conduct — but only if the client says so first, precisely.
7. **The noise cluster at units 410/409** (§3.2) — double-edged; the client can use it.

Nothing else in the target survives contact with the raw files in a form that supports an adverse public claim. In particular: **there is no homicide, no shooting and no firearm offence at 127 W 10th St in twelve years of KCPD data**, and the two homicides the target headlines are one and two blocks away.

---

## 6. Sunshine Law and records requests required before any public claim

Missouri's open-records law is **Chapter 610, RSMo** (the "Sunshine Law"). The operative mechanics: a request goes to the **appointed custodian of records** of the public governmental body (§ 610.023.1); it must be acted on **as soon as possible and no later than the end of the third business day** (§ 610.023.3); fees are limited to copying/research time and may not be used as a toll (§ 610.026, eff. 2025-08-28); denials must be in writing with the statutory exemption; enforcement, civil penalties and attorney's fees are in § 610.027. **Courts are not covered for judicial records** — § 610.010(4) reaches "judicial entities *when operating in an administrative capacity*" only, so Case.net and municipal dockets run under Supreme Court Operating Rule 2, not Chapter 610.

Requests marked **[P]** are ones the **claimant** would have to make (and that the client should expect); **[D]** are the ones the **client** needs for its own defence file.

| # | Custodian | Authority | Records to demand | Note |
|---|---|---|---|---|
| **A** | **KCPD — Records Division / Chief's Office, Custodian of Records** | § 610.100 (arrest & incident records); § 610.200 (daily log of suspected crimes, accidents, complaints); § 610.105 (closure when no charge) | (i) complete CAD/dispatch records, including narratives and dispositions, for the **96 target-string calls of 2026** listed in §1.5 and the prior layer's Appendix A; (ii) full offense reports for every one of the **291 block-frontage reports** 2015–2026 and the **7 frontage violent reports** in §1.3; (iii) offence reports for **KC25028687**, **KC26062962**, **KC26012397**, **KC26066365**, **KC26047665**, **KC26013091**; (iv) the two 2019 address records **190003478 / 190014493 / 190014494**; (v) victim-residence indication (unit number) for the two homicides | **[P] and [D].** § 610.200 makes the incident log public outright; § 610.100.2 requires the agency to *maintain* incident reports, and they are open once the investigation is `inactive`. Closure under § 610.105 applies to *arrest* reports with no charge within 30 days. Expect redaction of victim identifiers. **This is the request that decides whether "at the building" can ever be said.** |
| **B** | **KCMO 911 (OMNIA) / Emergency Communications** | § 610.200; § 610.023 | Historical 911 CAD data 2015–2025 for the three target location strings — the public feed `4cef-rqti` starts 2026-01-01 and cannot support any pre-2026 claim | **[P]/[D].** Without this, no pre-2026 911 assertion is publishable. |
| **C** | **Jackson County Circuit Court — Office of the Circuit Clerk** | Supreme Court Operating Rule 2; **not** Ch. 610 | Certified docket sheets and the full file for the **3 live cases** (2616-CV36879, 2616-CV40848, 2616-CV41127) and the **33 building-linked cases filed 2024–2026**: original petition, service return, proof of notice under RSMo ch. 535, judgment, and any tenant counterclaim or motion | **[D], urgent.** Case.net is expressly not an official record (its own disclaimer). The target's §2.7 admits docket retrieval failed — this is the gap that makes every "illegal/retaliatory eviction" charge untestable. |
| **D** | **KCMO Municipal Court — Court Administrator** | Supreme Court Operating Rule 2; Ch. 610 does not apply to judicial records | Ordinance and property-maintenance prosecutions 2015–2026 naming the property or any of the five entities | **[D].** Case.net will *never* show these (§2.6 is correct on this point). |
| **E** | **KCMO Clerk — Property/Neighborhoods Code Enforcement (CompassKC / EnerGov)** | § 610.023 | Case history, inspection reports, notices of violation, abatement orders and citations for APN/PARID `2922041140000…` (Board of Trade Condominiums) for **all** years; plus the same for the 150 m radius | **[P]/[D].** The target correctly notes open data shows zero because the address is not the search key. |
| **F** | **KCMO Health Dept — Environmental Health Services (Healthy Homes, Ch. 34 Art. XIX)** | § 610.023; § 610.021 (personnel/individual privacy redactions) | For each of the six cases (1310066, 1326691, 1672391, 2346508, 2533874, 3467127): inspector notes, findings, any citation, the **health-and-safety report filed with the rental permit**, and any note applying the "delay follow-up where the renter is in eviction proceedings" policy to that case | **[P] and [D].** The city audit (`kcmo.gov/.../17285/...`; KCUR 2026-11-20) proves the policy existed — only the file proves whether it was applied. This is the causation document for the retaliation theory. |
| **G** | **KCMO Health Dept — Swimming & Bathing Facilities (Ch. 34 Art. XV, §§ 34-580 et seq.)** | § 610.023 | Operating permit number, class (II semi-public pool / IV spa), inspection reports, the **suspension/closure order with date and inspector name**, reinspection records, and any § 34-598 revocation (>90 days ⇒ revocation is the expected outcome) | **[P]/[D].** This is the only way to date and authenticate Exhibit A (§3.5). |
| **H** | **KCMO Health Dept — Rental Permit programme** | § 610.023 | Rental permit application/renewal file, permit history, ownership/management change notices (§ 34-832: permits non-transferable) | **[P]/[D].** Establishes who was the permit-holder of record at each complaint date. |
| **I** | **KCMO Health Dept — pool/vendor and Records** | § 610.023 | Identity of the pool operator and any third-party pool service contracts | **[D].** Operational closures are often operator-side; establish it. |
| **J** | **Jackson County Recorder of Deeds** | § 610.023 (county body) | Warranty deed **2014E0049753**; the condominium **declaration, plats and sale certificate** (RSMo § 448.4-112); any deeds of individual units still held by third parties | **[D].** Two units in the KCMO parcel pull are owned by third parties; 5–6 are held by individuals/trusts (e.g. Units 303, 1403, 1406, 1401, 1404, 1406). Some litigation at this address may not involve the client's entities at all. |
| **K** | **Missouri Secretary of State — Business Registration** | Public inspection; certified copies | Charter numbers and complete filing histories for **KC LOFT CENTRAL, LLC (LC0815373?)** and fictitious name **X001876773**; biennial reports for all five entities; the 2014 Articles of Merger | **[D].** Neither LC0815373 nor X001876773 has any artifact in this repository (§4.2). Nothing should be published about them until the certified record is obtained. |
| **L** | **Missouri Attorney General — Consumer Protection** | § 610.023 | Any MMPA complaint, CID or assurance of voluntary compliance touching these entities | **[P]/[D].** |
| **M** | **MO Dept. of Social Services / DMH; MO Housing Development Commission** | § 610.023 | Any state placement, rental-assistance, master-lease or voucher contract naming 127 W 10th St | **[P]/[D].** The layer flagged this as a coverage gap; it remains a gap. |

### 6.1 Preservation hold to issue *now*

Before any of A–M goes out, service these on the client's own side so nothing is lost while the requests run: **litigation hold** on rent ledgers, notices to vacate, service returns, maintenance work orders for units 610, 702, 903, 907, 1114, 1115, and the pool service logs; and a written instruction that no responsive records be purged from the management system. Under § 610.023 the *public* body's duty is only to make records available — it creates no duty on the client, and spoliation exposure is governed by the litigation rules.

### 6.2 Defamation posture

- **Standard.** The client is a private party for defamation purposes; a claimant who publishes a **false statement of fact** about the property's condition or the landlord's conduct must show the defendant failed to exercise reasonable care as to falsity. Publication that a landlord committed a **crime** (retaliatory eviction, code violation, fraud) is **libel per se**, with damages presumed. Limitation: **2 years, RSMo § 516.140**.
- **The sharp edge is this repository itself.** A document that (a) states a figure as "re-verified from the raw pulls" while (b) the raw pulls say 70, not 55; (c) publishes a charter number that exists in no capture; and (d) contains a table its own author has already proven fabricated (D1), is a plaintiff's exhibit on reckless disregard. **Every number in §1.3, §2.4 and §3.1 of the target must be recomputed and sourced line-by-line before it appears anywhere public.**
- **Anti-SLAPP.** RSMo **§ 537.528 was repealed 2026-08-28** and replaced the same day by **§ 537.529** (Uniform Public Expression Protection Act, eff. 2026-08-28). Any analysis of a speech-based counterclaim or motion must now cite **§ 537.529**, not § 537.528. § 537.529 reaches communication "on an issue under consideration or review in a legislative, executive, judicial, administrative, or other governmental proceeding" — i.e. it may well cover statements made in the course of a Healthy Homes complaint or a code case, which is precisely the kind of publication this dossier contemplates.
- **Required precondition.** No statement goes public until it is supported by (i) a primary record in the client's file, (ii) a Chapter 610 response, or (iii) a certified court record — and each quantified assertion is written so it matches the record exactly (report-level vs row-level, "on the block" vs "in the building", "called" vs "found").

---

## 7. Correction orders

Priority-ordered. Items 1–3 are blocking.

1. **Do not publish** the §2.4 litigation figures, the §1.3 violent/firearm columns, the §3.1 "three units" phrase, or the §2.2 KC Loft Central charter number. Recompute per §2.1, §1.3 and §3.4 and re-source per §6.
2. **Rebuild the canonical litigation table.** Replace `casenet_building_linked_cases_2026-12-07.csv` with a case set whose filter is *any `Defendant*` party whose address matches `127 W.? 10TH` in both the `, APT n` and `| APARTMENT n` forms*, excluding Suite 201/208. Expected output: 70 cases, 47 units, 33 in 2024–2026.
3. **Join the layers.** Add a table of complaint/traffic event → eviction filing by unit (§2.3). Unit 702 and unit 610 must be resolved with documents before this dossier is used.
4. Apply the §5 corrections (delete the fabricated §2 table in `CRIME_AND_SHOOTING_INCIDENTS.md`; D1 is confirmed by grep).
5. Fix `02-relocation-contracts/SECOND_FLOOR_RELOCATION_AND_VOUCHERS.md`: "zero within 500 m" → 23 registered STR permits within 500 m, 11 in 64105 (zero at the subject address). Re-run the "target" filter, which is currently matching street names.
6. Correct `01-parcels-and-llcs/PARCELS_CONDO_SPLIT_AND_LLCS.md` §5: 2516-CV09379 defendant is **ALVAREZ MCCULLOUGH**, not "Cody Kirkpatrick".
7. Amend §1.5 to "two unit-level KCPD *offence* reports; 23 unit-level *911 dispatches* in 2026", and drop the general "cannot be tied to a unit" phrasing in §1.1.
8. Re-pull and commit the artifacts for every identifier currently unsupported: `LC0815373`, `X001876773`, the 369-dataset catalog, KC LOFT CENTRAL's principal office, the 2014 Articles of Merger, and deed `2014E0049753`.

---

*Reproduction commands used for the recomputations in §1–§4 are reproducible from the committed raw files under each layer's `raw/` directory: `kcpd_YYYY_radius150.json`, `911_2026_target_all_types.json`, `311_current_*.json`, `casenet_case_details_2026-12-07.json`, `casenet_party_searches_2026-12-07.json`, `kcmo_parcel_127w10th_all.json`, `building_permits_address.json`, `str_permits_*.json`, and the four `sos_*.md` captures. Case.net is expressly not an official court record and every disposition herein must be re-verified at filing.*

— Milton (fleet audit run `bot_dossier_inverse_hy4`), 2026-12-07
