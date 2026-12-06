# Layer 1 — The Dirt, The Condo Split, and The LLC Shell Game

**Subject:** Board of Trade Lofts (a.k.a. Board of Trade Condominiums), 127 W 10th St, Kansas City, MO 64105 — the 1924/1925 Kansas City Board of Trade Building at 10th & Wyandotte.
**Research date:** 2026-12-06. All counts and records below were pulled live from primary public systems; raw captures are in `raw/` in this folder.
**Standard:** Claims are tied to primary records (Jackson County iasWorld, KCMO Socrata, Missouri SOS, Missouri Case.net) or to the named secondary source. Where a conclusion is an inference from those records, it is labeled as such. Absence of a record is stated as "no record found," not as proof something never happened.

---

## 1. Executive finding

The historic building was legally fractured into **175 unit-level parcel records** in KCMO's dataset (and **170 BOT LLC PARIDs** in Jackson County's assessor) under the legal name **THE BOARD OF TRADE CONDOMINIUMS**, while a small number of bulk/common parcels stayed with **Library Lofts West, L.L.C.**[1][2][6] On **June 4, 2014**, the bulk owner deeded a large block of those units to **BOT LLC** for **$0** (Warranty Deed instrument **2014E0049753**) — two weeks after the original Missouri LLCs were wound up and a Delaware successor "BOT, LLC" was registered in Missouri. The same condo units carry a **Chapter 353 abatement, second phase, 2014–2028**, and are classified by the assessor as **commercial office condos**, yet today they are marketed and operated as **rental apartments** by KCLoftCentral / Embassy Properties. Missouri Case.net shows **25 cases for BOT LLC (24 evictions)** and **33 for Library Lofts West (26 evictions)** — the functional signature of a bulk rental operation running out of condo units, not a normal owner-occupant condominium association.

That chain — condo declaration → bulk $0 transfer between affiliate LLCs → tax-abatement continuation → apartment leasing and eviction dockets — is the core "condo split / LLC shell game" finding of this layer.[1][5][15]

---

## 2. Jackson County parcels: the condo split

### 2.1 The data universes

- KCMO Open Data "Parcel Data" dataset (`vrys-qgrz`, [data.kcmo.org](https://data.kcmo.org/resource/vrys-qgrz.json)) returns **177 rows for addresses beginning `127 W 10TH`** — **175 unit-level records** (`parceltype = 5`) plus **2 bulk/common records** (`parceltype = 1`) — (raw: `raw/kcmo_parcel_127w10th_all.json` / `.csv`); the parallel "Parcels" dataset (`6g4y-sh3m`) returns **170 rows** (raw: `raw/kcmo_parcels_v2_127w10th_all.json`).[1]
- Owner breakdown across the 177-row universe: **169 parcels `Bot LLC`**, **2 `Library Lofts West LLC`**, **2 `Ricci Lawrence R & Acosta Natasha R-Tr's`**, and one each to `Wetzel David N`, `Hall Matthew T`, `Acosta Natacha R Trustee &`, `Watts Sandra S`.[1]
- The Jackson County iasWorld Public Property Access Portal owner search for **`BOT LLC`** returns **170 parcels** (raw: `raw/joco_search_bot.html`), while `LIBRARY LOFTS WEST LLC` returns **1** assessed parcel plus the related common-area record.[2]

**Data-quality note:** KCMO's `condo` flag labels 176 rows "No" and only the common-element parcel "C"; the unit status is nevertheless established by Jackson County legal descriptions of each PARID as "THE BOARD OF TRADE CONDOMINIUMS---UNIT ...".[1][6]

**Interpretation:** the condominium split produced one assessor PARID per unit; 169 of the 175 unit-level records in KCMO's data, and 170 PARIDs in the county assessor's BOT LLC owner search, are now concentrated in a single LLC.[1][2][1][2] Six unit records remain under individual owners or family trusts in the KCMO data — the remnant of individual condo sales.[1]

### 2.2 Representative condo unit — primary record

Jackson County PARID **`29220411400001001`** (rendered `292204411400001001` on some tabs), address **127 W 10TH ST UNIT C-101**:

| Field | Value |
|---|---|
| Legal description | **THE BOARD OF TRADE CONDOMINIUMS---UNIT C-101** [6] |
| Section/Township/Range | 05/49/33 [6] |
| Primary class / land use | **C - COMMERCIAL**, **2281 - OFFICE CONDO** [3] |
| Neighborhood | CRO0401A; tax year 2026 [3] |
| Owner | **BOT LLC**, c/o **410 W 8TH, KANSAS CITY MO 64105**, owner #1579034 [3] |
| 2026 market / assessed | **$447,000 / $71,520** (land $580, building $446,420) [7] |
| Land | 3,049 sq ft / .07 acres, class C commercial [3] |

The county's dashed legacy APN for the same declaration is visible on third-party mirrors: unit 611 is `29-220-41-14-00-0-06-012`, i.e. the condo-block/unit pattern under the same `29-220-41-14` stem.

### 2.3 The bulk/common parcel

`LIBRARY LOFTS WEST LLC` — PARID **`29220411400000000`** (same `2922041140000…` stem as the units) — is class **R - RESIDENTIAL**, land use **1114 - SF CONDO VACANT**, **.11 acres**, NBHD **RKC00509** (raw: `raw/joco_search_libraryloftswest.html`).[2] This is the residual/common parcel left with the declarant entity after the units were deeded out.

### 2.4 When did the conversion happen?

**Verified:** the condominium legal name exists in the county record; the two original development LLCs were both formed **June 13, 2002**, and the $0 bulk transfer occurred in 2014.[5][8][11]

The **Chapter 353 "2nd Phase" abatement begins in 2014**, implying a first phase roughly 2004–2013 if the statutory 10+15 structure was used — an inference, not a recorded date.[4][19]

**Not verified:** no condominium declaration/plat recording date, no plat book/page, and no direct 2002–2004 conversion document was located in the county tabs (the "Plat Book/Page" field is blank).[6] The exact declaration recording date remains an open research item; the 2002 LLC formation date is the best-documented lower bound.[8][11]

---

## 3. The LLC shell game

### 3.1 Missouri Secretary of State entities (all primary SOS detail pages)

| Entity | Charter No. | Type / state | Formed | Status / key filings |
|---|---|---|---|---|
| BOT LLC (MO) | **LC0066445** | Domestic LLC, MO | 6/13/2002 | Term/Cancel. Notice of Winding Up **5/14/2014**, Articles of Termination **5/14/2014**. Agent: WS REGISTERED AGENT, INC., 4510 Belleview Ste 300, KCMO 64111 [8] |
| BOT, LLC (DE→MO) | **FL1401851** | Foreign LLC, DE | 5/14/2014 | **Active**. Foreign registration 5/14/2014, **Articles of Merger 6/2/2014**. Agent: WS REGISTERED AGENT, INC., 801 W 47th St Ste 500, KCMO 64112; registered-office address changed 12/30/2025 [9] |
| LIBRARY LOFTS WEST, L.L.C. | **LC0066500** | Domestic LLC, MO | 6/13/2002 | **Inactive - Merged**. **Articles of Merger (Non-survivor) 6/2/2014**. Same agent at 4510 Belleview Ste 300 [11] |
| EMBASSY PROPERTIES, INC. | **F00356508** | Foreign for-profit, KS | 8/21/1991 | **Good Standing**. Principal office **127 W 10th St Ste 208, KCMO 64105-1896** — inside the subject building. Agent: WS REGISTERED AGENT, INC., 801 W 47th St Ste 500. "Reminder for Failure to Pay Tax(es)" filed 9/9/2026 [10] |

**The flip, in exact sequence:** on **5/14/2014** the two 2002 Missouri LLCs filed termination/winding-up papers and a Delaware "BOT, LLC" registered in Missouri that same day.[8][9]

On **6/2/2014** Articles of Merger were filed (Library Lofts West as non-survivor); on **6/4/2014** Jackson County recorded a $0 warranty deed from `LIBRARY LOFTS WEST LLC` to `BOT LLC` covering the units.[5][9][11] All three entities used the same registered-agent firm, WS Registered Agent, Inc.[8][9][11] **Inference:** this is an affiliate-to-affiliate restructuring of the same development group, not an arm's-length sale — the $0 consideration and shared agent are the evidence; no deed or merger agreement was retrieved to name the individual members.

### 3.2 Management

- KCLoftCentral states its **main office is on the second floor of the Board of Trade Building at 127 W 10th Street** and describes itself as a locally owned developer/management company specializing in certified historic structures.[13]
- Its FAQ states: "All of our properties are professionally managed by **Embassy Properties, Inc., an affiliate of KCLoftCentral**, located at **127 W 10th Street, #201** Kansas City, Missouri 64105. Phone: (816) 474-2299."[12] The SOS record independently gives Embassy's principal office as **127 W 10th St Ste 208** and charter **F00356508**.[10] The #201/#208 discrepancy is a suite-number difference between marketing and corporate filings, not a different building.
- The FAQ also documents standard apartment operations — application/admin fees, 6–18 month leases, valet trash ($20/mo), flat water charges, pet fees, and a resident portal — and confirms the leasing office is inside the building.[12] The property page markets "Board of Trade Lofts" as **loft apartments**.[14]

**Finding on subleasing / failed condo sales:** the record is consistent with the units having been taken back and bulk-operated as apartments: 169 of 175 KCMO unit records are owned by one LLC, that LLC and its affiliate are named in dozens of eviction cases, and the site is marketed exclusively as rentals.[1][14][15] **No direct document stating "condo conversion failed" was found** — this is an inference from ownership concentration + rental marketing + eviction volume, not a quoted admission.

### 3.3 Entities checked with no record found

Searches of Missouri SOS, Jackson County records, and Case.net produced **no record tying** `Gold Crown Properties`, `Rockwell`, `Celtic Property Management`, `Whispering Lake`, or `KCBOCA303 LLC` to this address. `KCBOCA303 LLC` specifically returned **no Missouri entity and no Jackson County parcel results** (raw: `raw/joco_search_kcboca.html`). These names should not be repeated as owners without new primary evidence [unverified].

---

## 4. Tax abatements, TIF, PIEA and historic credits

### 4.1 Chapter 353 — confirmed on the condo units

Jackson County exemption tab for PARID `29220411400001001` (raw: `raw/joco_bot_1_exadmn_jac.html`, `.txt`):

- **Case # 6612935**, **Exemption Application # 6028348**
- **Exemption code D06 — "CHAPTER 353 ABATEMENT 2ND PHASE"**
- **Begin Year 2014, Ending Year 2028**
- Status: **A-ACCEPTED**
- Representative address: **410 W 8TH, KANSAS CITY MO 64105** — the same address on the BOT LLC owner record.[3][4]
- Exemption values: commercial exempt land **$93**, exempt building **$71,427**, exempt total **$71,520** (equal to the entire 2026 assessed value). Note: the county tab lists both exempt and taxable totals as $71,520; that internal inconsistency is preserved in the raw capture and should not be read as a resolved abatement percentage.[4][7]

A second exemption card for the same PARID records **Case # 6628139**, code **CID**, "COMMUNITY IMPROVEMENT DISTRICT," status A-ACCEPTED, same 410 W 8th representative address (raw: `raw/joco_bot_1_exadmn_jac_card2.html`).[4]

The county's **TIF tab for this unit shows "-- No Data --"** (raw: `raw/joco_bot_1_tifpar_jac.html`), so no TIF participation was found on the sampled unit. Chapter 353 policy in Kansas City allows improvement-tax abatement up to **75% for 10 years and 37.5% for 15 years**; the statutory structure is a 10-year full/partial exemption followed by a 15-year partial one.[19]

### 4.2 Historic credits / HUD / PIEA — not established

- KCLoftCentral says most of its developments involve "certified historic structures," which is consistent with but does not prove a federal historic tax credit claim for this specific building.[13]
- Secondary reporting says Kansas City's Chapter 353 tool benefited "Library Lofts" and that the related Library Lofts project received a **$1.5 million city loan** whose foreclosure threat led to a City Council extension ordinance — that reporting concerns the Library Lofts project, and its application to the Board of Trade parcel is **not established**.[17][18]
- **No record found** in the retrieved sources for a specific federal/Missouri historic preservation tax credit award, MHTC/HUD financing, PIEA, or LCRA abatement at 127 W 10th St [unverified].

---

## 5. Litigation, foreclosures, liens, code enforcement

Missouri Case.net litigant search (`org` search, Jackson County; raw: `raw/casenet_bot_llc_results.txt`, `raw/casenet_library_lofts_west_results.txt`):[15]

| Party searched | Cases found | Case types |
|---|---|---|
| **BOT LLC** | **25** | **24 × AC Rent and Possession** (evictions), 1 × AC Small Claims over $100 |
| **LIBRARY LOFTS WEST** | **33** | **26 × AC Rent and Possession**, 2 × AC Other Real Estate Actions, 2 × CC Tax Action Other, 1 × CC Trial de Novo, 1 × CC Property Damage, 1 × CC Other Tort |

- A 2025 BOT LLC eviction, **2516-CV09379** (filed 3/19/2025), has parties **BOT LLC** (plaintiff, c/o 1903 Wyandotte St Ste 100) and **Cody Kirkpatrick** (defendant) at **127 W 10th St, Apt 1014, Kansas City, MO 64105** — a direct court record tying the LLC to an individual unit in the building.[16]
- The petition/address on file with the court (1903 Wyandotte) differs from the assessor's c/o address (410 W 8th) and Embassy's office (127 W 10th #208); all are management/agent addresses for the same entity, not evidence of separate ownership.[3][10][16]
- The year span visible in the docket lists runs from **2005/2006** (Library Lofts West evictions) through **2025** (BOT LLC evictions).[15]
- **No record found** in these searches for a condo-association dispute, mechanic's lien, foreclosure action, or code-enforcement proceeding against the building or these entities [unverified].

---

## 6. Open items for later layers

1. Obtain the recorded **condominium declaration/plat** from the Jackson County Recorder of Deeds to fix the exact conversion date and original unit count (county's "Plat Book/Page" field is blank).[6]
2. Pull the **2014 Articles of Merger** and warranty deed `2014E0049753` from the recorder to identify the individual members/principals behind BOT, LLC and Library Lofts West.
3. Check the **Missouri SHPO / NPS tax-credit project files** and KCMO Council legislation for the Chapter 353 development contract corresponding to exemption case 6612935 and its compliance conditions.
4. Cross-reference the 169–170 BOT LLC PARIDs against current lease rosters to quantify exactly how many condo units are rented rather than owner-occupied.

---

## Sources

[1] https://data.kcmo.org/resource/vrys-qgrz.json
[2] https://publicaccess.jacksongov.org/search/commonsearch.aspx?mode=realprop
[3] https://publicaccess.jacksongov.org/Datalets/Datalet.aspx?mode=profileall&sIndex=0&idx=1&LMparent=20
[4] https://publicaccess.jacksongov.org/Datalets/Datalet.aspx?mode=exadmn_jac&sIndex=0&idx=1&LMparent=20
[5] https://publicaccess.jacksongov.org/Datalets/Datalet.aspx?mode=sales_summary&sIndex=0&idx=1&LMparent=20
[6] https://publicaccess.jacksongov.org/Datalets/Datalet.aspx?mode=full_legal&sIndex=0&idx=1&LMparent=20
[7] https://publicaccess.jacksongov.org/Datalets/Datalet.aspx?mode=valuesall&sIndex=0&idx=1&LMparent=20
[8] https://bsd.sos.mo.gov/BusinessEntity/BusinessEntityDetail.aspx?page=beSearch&ID=620115
[9] https://bsd.sos.mo.gov/BusinessEntity/BusinessEntityDetail.aspx?page=beSearch&ID=3615908
[10] https://bsd.sos.mo.gov/BusinessEntity/BusinessEntityDetail.aspx?page=beSearch&ID=511902
[11] https://bsd.sos.mo.gov/BusinessEntity/BusinessEntityDetail.aspx?page=beSearch&ID=620168
[12] https://kcloftcentral.com/frequently-asked-questions
[13] https://kcloftcentral.com/about
[14] https://kcloftcentral.com/for-rent/board-of-trade-lofts
[15] https://www.courts.mo.gov/casenet/nameSearch.do?newSearch=Y
[16] https://www.courts.mo.gov/casenet/cases/newHeader.do?inputVO.caseNumber=2516-CV09379&inputVO.courtId=CT16
[17] https://www.thepitchkc.com/lifestyles-of-the-rich-and-subsidized
[18] https://www.thepitchkc.com/real-loft-living
[19] https://edckc.com/what-we-do/land-development/chapter-353
