# Missouri & Kansas City Renter Rights — Baseline Legal/Regulatory Audit

**Subject property:** Board of Trade Lofts (formerly Board of Trade Condominiums), 127 W 10th St, Kansas City, MO 64105.
**Audit date:** 2026-12-06.
**Purpose:** Establish the state and local legal baseline for the dossier's fact-specific allegations (upfront move-in charges, an indoor pool/spa closed by the Kansas City Health Department, alleged mid-lease fees and vendor surcharges, a fractured condominium building converted to rental use, and emergency-housing placements in a market-rate building).
**Method:** Official primary sources retrieved and verified with `web_search` / `web_extract` and the Firecrawl CLI (credential kept out of the repo). Statutes quotes are from the Missouri Revisor; ordinances from Municode or KCMO clerk/PDF records; case law from Justia. Every proposition below carries a numeric source marker `[n]`; the URL for each marker is in the [Sources](#sources) block. Quoted language is verbatim; inferential or unsettled points are labeled as such.

> **Not legal advice.** This is an investigative research baseline. Statutory applicability to particular facts, limitations periods, and remedies require review by licensed Missouri counsel.

---

## 0. Executive summary — strongest legal hooks

| Priority | Hook | Primary authority | Why it matters here | Fact still needed |
|---|---|---|---|---|
| 1 | **Two-month cap on any security deposit "however denominated," including KCMO's duplicate local cap and one-charge-only rule** | RSMo § 535.300.1, .8 [1]; KCMO Code § 34-848.1(b) [12], current codification [13] | A $2,000+ "move-in fee," "amenity deposit," or similar up-front charge is capped if it secures any lease obligation. KCMO also says the charge may be made **only once**. | Lease/payment ledger showing labels, amounts, rent, and whether multiple charges were collected. |
| 2 | **Wrongful deposit withholding = double damages; 30-day return/itemization; pre-move-out inspection notice** | RSMo § 535.300.3–.6 [1] | Objective statutory damages; no need to prove bad faith beyond wrongful withholding. | Move-out notices, itemization, deposit ledger, inspection notice. |
| 3 | **Implied warranty of habitability covers common areas and building systems; breach usable as defense and affirmative claim** | *King v. Moorehead*, 495 S.W.2d 65 (Mo. App. 1973) [7]; *Detling v. Edelbrock*, 671 S.W.2d 265 (Mo. banc 1984) [8] | A closed pool/spa, if promised and part of the leased package/common areas, is not automatically "mere amenity" — Detling expressly extends habitability to common areas the tenant uses. | Lease/ad language promising pool/spa, proof of tenant use, duration and cause of closure. |
| 4 | **Healthy Homes complaint → inspection within 48 hours; anti-retaliation; fee-passing itself is retaliation** | KCMO Code §§ 34-832, 34-846, 34-848, 34-848.1; Tenant FAQ [24]; Tenant Info [9] | Direct city enforcement lever independent of court; any fee increase after a complaint is a separate ordinance violation. | 311/complaint numbers, dates, subsequent charges/fees. |
| 5 | **Mandatory pre-lease disclosure of prior 24 months of code deficiencies/citations and utility liability** | KCMO Code § 34-848.2 [12], current [13] | If pool/spa closures generated health citations, owners had to disclose them to new tenants; failure is an independent violation and MMPA concealment hook. | Code case history for the property; leases signed after citations. |
| 6 | **MMPA: deception, false promise, concealment, "unfair practice," and unilateral breach of unambiguous contract terms** | RSMo §§ 407.010, 407.020, 407.025 [6][3][21]; 15 CSR 60-8.020, 60-8.070 [4] | Advertising an amenity unavailable for ~a year, adding undisclosed fees, and vendor surcharges may be actionable without proving intent; post-2020 private-action elements must be pleaded. | Ads, lease, fee schedule, vendor terms, notice of increases, ascertainable loss. |
| 7 | **Pool/spa may not operate without permit; suspension requires locked/closed facility; >90 days = revocation** | KCMO Code §§ 34-580, 34-584, 34-598, 34-599 [16]; Pool Permit Application [17] | A year-long closure is consistent with suspension/revocation/non-renewal; operating or advertising an unpermitted pool would be separately unlawful. | Permit status, inspection reports, closure notices (cf. Exhibit A photo). |
| 8 | **Condominium conversion: 120-day notice; 60-day sale-certificate timing; failure is a defense to possession** | RSMo § 448.4-112 [15] | "Condominiums" → "Lofts" rental operation triggers conversion-notice rules; heightened protections apply to low/moderate-income elderly and disabled tenants. | Declaration, conversion date, sale certificate, tenant notices. |
| 9 | **Emergency housing/relocation assistance only when director orders property/area vacated; city tenant support and right-to-counsel infrastructure** | KCMO Code § 34-869 [13]; Ch. 35 right to counsel [23]; TBOR [11] | Mixed emergency-placement contracts in a market-rate building should be tested against these channels; no general disclosure statute found — **gap flagged**. | Placement contracts, referrer, funding source, tenant notices. |

---

## 1. Security deposits and up-front fees

### 1.1 State law — RSMo Chapter 535, § 535.300

Missouri's deposit statute is the starting ceiling:

> "A landlord may not demand or receive a security deposit in excess of two months' rent." — RSMo § 535.300.1 [1]

The definition is functional, not label-dependent:

> "As used in this section, the term 'security deposit' means any deposit of money or property, however denominated, which is furnished by a tenant to a landlord to secure the performance of any part of the rental agreement, including damages to the dwelling unit." — RSMo § 535.300.8 [1]

**Application to $2,000+ up-front charges.** If monthly rent is below $1,000, an aggregate up-front charge above two months' rent is facially suspect regardless of whether the lease calls it a "move-in fee," "holding fee," "admin fee," "amenity deposit," or "security deposit." The statute excludes only "any money or property denominated as a deposit for a pet on the premises" [1]. **Open question:** a genuinely nonrefundable fee that does not secure performance (e.g., a bona fide application fee) may fall outside § 535.300; classify each charge by function, not name, and confirm with counsel.

Additional state requirements [1]:

* **Holding:** deposits must be held for the tenant in a federally insured bank, credit union, or depository institution; interest belongs to the landlord (§ 535.300.2; governmental landlords exempt).
* **Return/itemization:** within **30 days after termination**, landlord must return the full deposit or furnish a **written itemized list** of damages withheld plus the balance (§ 535.300.3). Mailing to the tenant's last known address satisfies the section.
* **Permitted withholdings:** unpaid rent under the agreement; restoration to move-in condition, ordinary wear and tear excepted (with a detailed carpet-cleaning receipt mechanism); actual damages from inadequate termination notice with reasonable mitigation (§ 535.300.4).
* **Inspection:** reasonable written notice of the date/time of post-termination inspection, with tenant right to be present (§ 535.300.5).
* **Penalty:** "If the landlord wrongfully withholds all or any portion of the security deposit in violation of this section, the tenant shall recover as damages twice the amount wrongfully withheld." (§ 535.300.6 [1]). The statute preserves the landlord's right to recover actual damages above the deposit and bars tenants from applying the deposit to rent (§ 535.300.7).
* Judicial note: double damages under § 535.300 do **not** apply to commercial property tenants (*PDQ Tower Services, Inc. v. Adams*, 213 S.W.3d 697 (Mo. App. W.D. 2007), noted in the Revisor's history for § 535.300 [1]).

### 1.2 Kansas City's parallel, stricter rule

Ordinance 190935 (effective Dec. 12, 2019) added KCMO Code § 34-848.1(b):

> "no owner shall require a security deposit or any deposit of money or property, however denominated, which is furnished by a tenant to a landlord to secure the performance of any part of the rental agreement, including damages to a unit, that exceeds the amount of two months' rent charged to the tenant for that residential unit. Such payment shall only be charged once." [12]

The current codified version uses "furnished by a tenant to a property owner" and retains the **one-charge-only** clause [13]. This is an independent ordinance violation, not merely a restatement of state law. It also means a second "re-deposit" after a transfer/renovation or a duplicate charge at move-in should be treated as a separate violation.

**Related KCMO entry rule.** The original ordinance text required **48 hours'** advance written notice for non-consensual entry [12]; the current codified § 34-848.1(c)(2) states **not less than 24 hours** [13]. Use the current code for present-day notice analysis, but retain the ordinance text for leases entered while the 48-hour version applied. Both versions require reasonable hours, attempted scheduling, specified date/time/person/reason, and limit entry to inspection/repairs/services/showing; both permit no-notice entry for extreme hazard, ongoing criminal activity, or abandonment, and prohibit harassment or abuse of access [12][13].

---

## 2. Implied warranty of habitability, common areas, and constructive eviction

### 2.1 *King v. Moorehead* (Mo. App. 1973)

The court abandoned caveat emptor for urban residential leases, adopting the "package of goods and services" concept (adequate heat, light, ventilation, plumbing, secure windows/doors, sanitation, maintenance) and recognizing both constructive eviction and an implied warranty [7]. On constructive eviction:

> "A constructive eviction arises when the lessor, by wrongful conduct or by the omission of a duty placed upon him in the lease, substantially interferes with the lessee's beneficial enjoyment of the demised premises." [7]

*King* involved Kansas City housing-code violations (rodents/vermin, defective wiring, leaking roof, inoperative toilet, unsafe ceilings), and held such allegations could be a defense to a rent claim [7]. *King* is the root authority; *Detling* supplies the elements most often quoted.

### 2.2 *Detling v. Edelbrock*, 671 S.W.2d 265 (Mo. banc 1984)

> "We hold, therefore, that a landlord impliedly warrants the habitability of leased residential property." [8]

The warranty runs "at the inception of the lease" and throughout the term, covering "facilities and service vital to the life, health and safety of the tenant" [8]. Critically for a condominium-to-rental conversion:

> "Also, the violation must affect the tenant's dwelling unit or the common areas which he uses." [8]

The court approved the *King* factors — nature of deficiency, effect on life/health/safety, duration, age of structure — and required notice and a reasonable opportunity to cure:

> "The tenant is under an obligation to give the landlord notice of the deficiency or defect not known to the landlord and to allow a reasonable time for its correction." [8]

The pleading elements are: (1) residential lease; (2) dangerous/unsanitary conditions materially affecting life, health, safety; (3) reasonable notice to landlord; (4) failure to restore habitability [8]. Remedies include breach as a defense to possession/rent and an affirmative action for impaired enjoyment and consequential damages [8]. In *Detling* itself, tenants pleading code violations affecting "individual apartments, common areas, and central building systems" survived dismissal [8].

**Pool/spa hook:** If the lease or advertising promised indoor pool/hot tub access, and the tenant used or was denied use of that common area, *Detling* supports framing the year-long closure as a potential warranty breach — particularly if caused by landlord's failure to maintain or obtain permits. A closure for health-code reasons may be defended as required by law; the strong theory is not "pool must stay open at all costs" but (a) deceptive continued advertising/charging, (b) failure to disclose, and (c) failure to repair/restore within a reasonable time after notice.

### 2.3 Nuisance, receivership, and self-help statutes

* **RSMo § 441.500(13)** defines "nuisance" as a housing-code maintenance violation that the code official reasonably believes "constitutes a threat to the public health, safety or welfare" [18]. § 441.500 also defines "dwelling unit" broadly (occupied, used, or held out for use as a abode, whether occupied or vacant) and "owner" to include record and beneficial owners, mortgagees in possession, assignees of rents, trustees, lessees, agents, and "any other person in control of a dwelling unit" [18] — useful when an LLC/property manager/condo association each claim not to be the responsible party.
* **RSMo § 441.510** lets a county, municipality, local housing corporation, or neighborhood association apply for a **receiver** to abate code violations threatening public health/safety/welfare, with 60 days' advance notice to interested parties [19]. *Detling* arose from exactly such a receivership [8].
* **RSMo § 441.233.1** makes landlord/agent removal or exclusion of a tenant or property without judicial process, including removing doors/locks, forcible entry and detainer; **§ 441.233.2** does the same for willful interruption of essential services (electric, gas, water, sewer), with a health/safety exception [29]. See also RSMo § 534.020's forcible-entry definition [27].
* These statutes reinforce that a landlord may not use utility shutoffs, lock changes, or "amenity removal" as self-help leverage during a habitability dispute.

---

## 3. Repair and deduct — RSMo § 441.234 (exact conditions and caps)

The remedy is narrow and condition precedent-heavy [2]:

1. **Tenant eligibility:** lawfully resided on the premises for **six consecutive months**; paid **all rent and charges** due during that time; received **no uncured written notice** of any lease/house-rule violation.
2. **Substantive trigger:** a condition on residential premises that "detrimentally affects the habitability, sanitation or security of the premises" **and** constitutes a violation of a local municipal housing or building code.
3. **Cost cap:** reasonable cost must be **less than $300 or one-half of the periodic rent, whichever is greater**, but the cost **may not exceed one month's rent**. Example: with $1,200 rent, the ceiling is $600 (greater of $300 / $600); with $400 rent, the ceiling is $400 (greater of $300 / $200, capped at one month).
4. **Notice and cure:** tenant notifies landlord in writing of intent to repair at landlord's expense; landlord has **14 days** to correct (or "as promptly as required in case of an emergency").
5. **Dispute path:** if landlord gives a written statement within the notice period disputing necessity, tenant may not deduct without first obtaining a **written certification from the local municipality/government entity** that the condition violates a local housing/building code; then landlord gets 14 days from the later of certification or original notice.
6. **Performance:** work must be done in a workmanlike manner; tenant submits an **itemized statement with receipts**; deduct actual reasonable documented cost, not exceeding the cap.
7. **Exclusions/limits:** no deduction where tenant, family, or invited persons caused the condition; aggregate deduction capped at **one month's rent per 12 months**; no lease waiver of the rights is enforceable; remedy is non-exclusive [2].

**KCMO Tenants' Bill of Rights** restates the same framework and the $300/half-rent formula [11]. Note the resolution's phrasing "whichever is more" should be read with the statute's full clause and one-month absolute cap [2][11].

**Pool/spa application:** Repair-and-deduct is unlikely to fund a full pool refurbishment (one-month cap). It is more useful for discrete code violations (e.g., a broken common-area light, leak, guardrail, or safety device) after written notice and Healthy Homes certification.

---

## 4. Uninhabitable premises, unsafe common areas, and disclosure duties

### 4.1 State condominium-conversion notice — RSMo § 448.4-112

For a "conversion building," the declarant (and a person in the business of selling real estate for their own account who intends to offer units) must give each residential tenant/subtenant in possession notice **no later than 120 days before** requiring vacancy, plus the original sale certificate **at least 60 days** before the later of the end of that 120-day period or the required vacancy date [15]. The notice must set out tenant rights and be hand-delivered or mailed; tenants may not be required to vacate on shorter notice (except nonpayment, waste, or disturbance), and tenancy terms may not be altered during the protected period [15]. Enhanced rights exist for **low/moderate-income elderly tenants** (3-year occupancy with up to four 1-year renewals) and **disabled tenants** (1-year with up to two renewals) who timely elect in writing [15]. Most importantly:

> "Failure of a declarant to give notice as required by this section is a defense to an action for possession." [15]

**Application:** Verify whether the "Board of Trade Condominiums" → "Board of Trade Lofts" transition involved a declarant offering units and whether current rental leases were issued after a conversion. If the building's fractured condominium units are held by different owners but rented as one apartment operation, identify who is the "declarant" and who is the "owner" under § 441.500 [18].

### 4.2 KCMO pre-lease disclosure — Code § 34-848.2

Before entering a residential rental contract, the owner must furnish [12] (current version [13]):

* a written **utility estimate** included in the lease, with a good-faith accuracy effort and specification of tenant liability for **common-space utilities**;
* "A written description of all notices of deficiencies and citations issued to the owner of the property of which the rental unit is a part during the prior twenty-four months" under Chapters 34, 48, and 56, plus known existing prohibited deficiencies; and
* a copy of the tenant bill of rights published by the Rental Housing Assistance Unit under § 35-10.

**Application:** A Health Department pool/spa closure, if citation-backed, should have been disclosed to tenants signing leases in the following 24 months. Request those disclosures for every lease in the dossier timeframe.

### 4.3 Other disclosure/anti-concealment hooks

* **MMPA concealment:** RSMo § 407.020.1 bars "concealment, suppression, or omission of any material fact in connection with the sale or advertisement of any merchandise in trade or commerce" [3]. With "merchandise" including real estate and services [6], failure to disclose known closure/citation history in lease negotiations is a potential MMPA theory (subject to the elements in § 407.025 [21] and the Detling caveat in § 5.1 below).
* **Healthy Homes standards:** KCMO Healthy Homes Rules require common areas to be maintained by the owner in clean/sanitary condition [14]; units free of visible moisture/leaks, damp odor, humidity ≤50% [14]; suspect mold from water incursion to be remediated after the moisture source is fixed [14]; and pest-free premises [14]. These standards support "unsafe common area" and habitability theories independent of the pool.

---

## 5. Missouri Merchandising Practices Act (MMPA)

### 5.1 Scope and the *Detling* caveat — read this before asserting MMPA

* **Definitions:** RSMo § 407.010(4) defines "Merchandise" as "any objects, wares, goods, commodities, intangibles, real estate or services"; § 407.010(6) defines "Sale" to include "any sale, lease, offer for sale or lease, or attempt to sell or lease merchandise for cash or on credit"; § 407.010(5) defines "Person" to include natural persons, corporations (for-profit and not-for-profit), "business entity or association," and agents/employees/officers [6].
* **Unlawful practice:** RSMo § 407.020.1 declares unlawful "any deception, fraud, false pretense, false promise, misrepresentation, unfair practice or the concealment, suppression, or omission of any material fact in connection with the sale or advertisement of any merchandise in trade or commerce" — and applies whether committed before, during, or after the sale [3].
* **Limited exemption:** § 407.020.2(3) exempts only a narrow **new-residence sale** with an express builder/third-party warranty and a prescribed all-caps disclaimer; "residence" there means a single-family house through quadruplex or a condominium/cooperative unit with common areas [3]. It is not a general rental exemption.
* **The caveat:** In *Detling* (1984), the Missouri Supreme Court held the then-version of the MMPA did **not** reach an ordinary residential lease because "The provision of such matters within the lease, however, does not alter the underlying nature of the transaction, which is the acquisition of the right to use the lessor's real property." [8] The Revisor shows § 407.010 was amended effective **May 1, 1986** (S.B. 685) to add "real estate" to "merchandise" [6]. **Textual inference (verify with recent case law):** post-1986, the statutory definition expressly covers real estate and leases, so *Detling*'s MMPA holding is likely superseded by statute; its habitability holding remains intact. Treat MMPA as a **strong but needs-current-authority** theory, not a settled winner.
* **Private action:** RSMo § 407.025.1 permits a person who "purchases or leases merchandise primarily for personal, family or household purposes" and suffers an ascertainable loss from a § 407.020 practice to sue for actual damages [21]. Post-2020 amendments require the plaintiff to show (a) reasonable consumer conduct, (b) the practice would cause a reasonable person to enter the transaction, and (c) individual damages with objective evidence; a court may dismiss if the practice is unlikely to mislead a reasonable consumer [21]. Relief may include punitive damages, attorney's fees, and equitable relief; class actions are authorized with similar showings [21]. Accrual is on purchase/lease or receipt notice of the unlawful practice [21].
* **Public enforcement:** The Missouri AG enforces the MMPA, mediates complaints, and accepts consumer complaints (including documents such as contracts, invoices, brochures, and canceled checks); the AG cannot give legal advice to individuals [22]. Section 407.100 supplies injunctive/restitution powers; § 407.110 imposes civil penalties for violating injunction/restitution orders [20].

### 5.2 Application A — advertising amenities unavailable for nearly a year

If the lease, listing, website, or marketing materials promised an "indoor pool & hot tub" while the Health Department had closed them, the following MMPA theories are available [3][6][21]:

* **False promise/misrepresentation or deception** — a factual claim of availability when the landlord knew or should have known of the closure.
* **Concealment/omission of material fact** — non-disclosure of citations/closure history (reinforced by KCMO § 34-848.2 [12]).
* **Unfair practice** — 15 CSR 60-8.020 defines an unfair practice as one that (A) offends public policy or is "unethical, oppressive or unscrupulous" and (B) risks or causes substantial consumer injury, and expressly states: "Proof of deception, fraud, or misrepresentation is not required to prove unfair practices as used in section 407.020.1., RSMo." [4]
* **Materiality/transaction nexus** — under § 407.025, the plaintiff must show the practice would cause a reasonable person to enter the transaction and must prove individual damages (e.g., rent premium attributable to the amenity, fee paid, or quantified loss of use) [21].

**Evidence to preserve:** dated listing screenshots, lease amenity clauses, amenity photographs (including Exhibit A), KCMO closure notices/permit records, dated complaints, and rent/fee history.

### 5.3 Application B — unilateral mid-lease fee increases

15 CSR 60-8.070 is the narrowest fit:

> "It is an unfair practice for any person in connection with the sale of merchandise to unilaterally breach unambiguous provisions of consumer contracts" [4]

The rule's preamble says the enumerated practices are not exhaustive and are violative of § 407.020 [4]. Use this where the lease fixed a fee or service bundle and the landlord later added or increased a charge without consideration or consent. Pair with:

* common-law contract breach and the implied warranty [8];
* KCMO's anti-retaliation rule if the increase followed a code complaint — "The passing of fees from an owner or permit holder to a tenant shall be considered retaliation." [12];
* § 535.300 if the increased charge is actually a deposit "however denominated" [1].

**Element warning:** § 407.025's reasonable-consumer and objective-damage requirements apply to feeclaims too; quantify the exact amount charged and tie it to the lease promise [21].

### 5.4 Application C — third-party vendor junk fees (laundry example)

Facts alleged in the dossier: CSC ServiceWorks doubled laundry-machine prices without notice and imposed a $0.25 surcharge/fine for not using its mobile app.

Legal framing:

* **Vendor as MMPA "person":** § 407.010(5) expressly includes corporations, business entities, and agents within "person" [6]; § 407.020.1 reaches "any person" using deception or unfair practices in connection with sale/advertisement of merchandise (services included) [3][6]. The vendor's own undisclosed pricing changes or app-only surcharge may therefore be independently actionable if they induced the transaction or caused ascertainable loss [21].
* **Landlord liability:** MMPA reach depends on agency/authorization or a deceptive lease representation. If the lease names the vendor, promises a fixed rate, or the landlord receives revenue/share, plead the landlord as principal/agent; § 407.010(5)'s "agent" language supports this [6]. **Do not assume** vendor conduct is automatically the landlord's.
* **Unfair-practice route:** 15 CSR 60-8.020 does not require proof of deception; an oppressive or unscrupulous practice causing substantial injury suffices [4]. A nominal $0.25 "fine" is small individually but class-wide damages may be aggregable under § 407.025.5 [21].
* **Unilateral-breach route:** if the lease or posted machine terms promised a price, 15 CSR 60-8.070 supplies the hook [4].
* **KCMO fee-passing:** fees arising from Healthy Homes (late fees, permit review fees, re-inspection fees) may not be charged to tenants — "The passing of fees from an owner or permit holder to a tenant shall be considered retaliation." [12]. A vendor surcharge is not automatically within this clause; tie it to a code-fee pass-through or a retaliatory act after a complaint.
* **Practical route:** file an AG consumer complaint with contracts, screenshots, receipts, and notices [22]; preserve app terms and transaction logs.

---

## 6. Kansas City, Missouri ordinances

### 6.1 Tenants' Bill of Rights — Resolution 190934 and Ordinance 190935

* **Resolution 190934** (Nov. 2019) establishes the Tenants Bill of Rights. Section 1 declares binding municipal rights; Section 2 lists **aspirational** rights the Council supports legislating (mandatory disclosure of past unit issues, utility-cost disclosure, affordable HVAC, relocation assistance on forced moves, privacy/entry notice, just cause, and tenant-rights education) [11]. Do not cite Section 2 as standalone binding law.
* **Ordinance 190935** (Dec. 12, 2019) amended Chapters 2, 34, and 35, adding/renumbering §§ 34-831, 34-848.1, 34-848.2, 34-869, and Ch. 35 provisions [12].
* Binding rights in Resolution 190934 § 1 include:
  * **Safe/accessible housing** — minimum health/safety standards (§ 34-830) and working amenities including water heating, heating, water/sewer lines, plumbing/electrical fixtures, **lighted common halls and stairways**, cooking/heating appliances (§§ 56-186, 56-188, 56-189, 56-233, 56-252) [11].
  * **Freedom from discrimination and retaliation** — including "Increasing charges, reducing services, passing any rental permit fees from the owner to the tenant, evicting or threatening to evict the tenant, or otherwise harassing the tenant in retaliation is prohibited" (§§ 50-109, 48-51(g)(1), 34-848(c), 38-111) [11].
  * **Fair compensation** — forcible-entry double damages (§§ 534.020, 534.330 RSMo) and security-deposit double damages (§ 535.300 RSMo) [11].
  * **Organize/bargain** — no rent increase, service reduction, or eviction because a tenant organized or joined a tenants' union (§ 50-109); repair-and-deduct restated (§ 441.234 RSMo) [11].

### 6.2 Healthy Homes Rental Inspection Program — correction on article number

**Correction to the research prompt:** the program is codified at **KCMO Code Chapter 34, Article XIX** ("Healthy Homes Rental Inspection Program"), §§ 34-830 et seq. — **not Article XVI**. Article XVI is "Lodging Establishments" [16]. KCMO's own tenant page links the program to Article XIX [9].

Key provisions [13]:

* **§ 34-831 definitions** — "rental unit" includes "any grounds, or other facilities or area promised for the use of a tenant" (so promised pool/spa areas can be within the program's scope); "owner" includes agents/designees; "utilities" means lawful heat, lighting, wastewater, and potable hot/cold water "in accordance with habitability standards."
* **§ 34-832** — no offer to rent without a valid rental permit; all owners of residential rental property must obtain one; permits/fees non-transferable on ownership/management change; leases under 30 consecutive days excluded.
* **§ 34-846** — complaint-based inspections plus a director-determined percentage of random annual inspections; non-complaint inspections based on past violations; occupied-unit inspections generally require exigent circumstances or ≥5-day notice except tenant complaints [13].
* **§ 34-848(c)** — anti-retaliation: no eviction/non-renewal/altered terms for reporting code violations or organizing; no utility/service shutdown in retaliation; and the fee-passing rule quoted above; **§ 34-848(e)** makes lease waivers of Article XIX rights a violation [13].
* **§ 34-848.1** — 2-month deposit cap/one charge; entry notice (48 hours in original ordinance [12], 24 hours in current code [13]); no refusal of lawful rent; no harassment; no violation of Chapters 441, 534, or 535 RSMo [13].
* **§ 34-848.2** — pre-lease disclosures (utility estimate, 24-month citations/deficiencies, tenant bill of rights) [12][13].
* **§ 34-861 / § 34-863 / § 34-865** — appeals to the Rental Housing Appeal Board within 30 days; ordinance violations apply to owners, permit holders, agents, designees, employees; failure to obtain/renew a permit is a violation; director may seek judicial relief [12].
* **§ 34-866** — notice service methods (personal, first-class mail to owner/tenant, including "occupant") [13].
* **§ 34-868** — Rental Housing Appeal Board includes a tenant representative and may issue subpoenas; judicial review under Chapter 536 RSMo [13].
* **§ 34-869** — emergency housing/relocation assistance when the director orders property or areas vacated, locked, or secured, for qualified low-income tenants: up to 3 months' relocation; moving/storage; application fees, security deposits, utility deposits; first month's rent; delinquent rent/late fees/utilities (≤3 months) [13].

**Tenant complaint process (official KCMO guidance):** file by 311, the Healthy Homes line (816-513-6464), or walk-in at 2400 Troost Ave, Suite 3600; complaints are logged, assigned, and "The inspector will contact the complainant within 48 hours to schedule an inspection time" [9]. Tenant FAQs add: no tenant fee; anonymous complaints accepted; no inspection once an eviction is filed until court process completes; retaliation prohibited; the ordinance applies to rentals over 30 days; HUD-inspected units are exempt [24]. Landlord-side guidance confirms all owners must register and lists application documents [10].

### 6.3 Pool and spa regulation — Chapter 34, Article XV

* **§ 34-580** — Article XV governs licensing, construction, maintenance, operation, repair, water safety, health and sanitation for swimming/bathing facilities; applies in addition to other laws; excludes single-family residential pools [16].
* **§ 34-581** — defines "semi-public pool" to include apartments and condominiums, and "spa" as a commercial whirlpool/hot tub (≤4 ft depth) [16]. The KCMO Health Department permit application likewise classifies apartment/condominium pools as **Class II Semi-Public** and hot tubs/spas as **Class IV Spa** [17].
* **§ 34-584** — operating permit required for all persons/entities owning/operating/maintaining bathing facilities [16].
* **§ 34-598** — on suspension after hearing, the director "shall make an order that the area or facility in violation remain locked, secured or closed" with closure signage; failure to secure/maintain signs can lead to revocation; reinspection and $50 reinstatement fee; and "Suspensions in effect longer than 90 days shall result in a revocation." [16]
* **§ 34-599** — after revocation, the facility "shall not remain in operation and shall be secured in a fashion deemed satisfactory by the director" [16].
* **Permit application:** "Pools and spas are not permitted to operate until an inspection has been made and the permit delivered." [17]

**Dossier application (Exhibit A):** the photo at `evidence/photos/2026-12-06_kc-health-dept-pool-spa-closed.jpg` shows a posted "SPA IS CLOSED AT THIS TIME" sign and a "CITY OF KANSAS CITY, MO. HEALTH DEPARTMENT — POOL CLOSED" tag. The photo does **not** itself show a date or cause. Treat "closed since January" as an allegation to corroborate through permit/inspection/closure records. If the closure exceeded 90 days, § 34-598(f) makes revocation the expected outcome; continued advertising or charging for the amenity then strengthens the MMPA concealment theory [16][3][21]. If the landlord removed or shut off a promised service because tenants complained, § 34-848(c)(2) supplies a retaliation hook [13].

### 6.4 Chapter 35 — tenant support and right to counsel

Ordinance 211067 (passed Dec. 9, 2021) created KCMO Code Ch. 35, Article III, "Tenants' Right to Counsel," §§ 35-20–35-25, with the stated "goal of increasing tenant access to legal representation in eviction and other proceedings related to rental housing" [23]. Chapter 35 also houses the Rental Housing Assistance Unit, which provides tenant education, legal-resource information, and Healthy Homes process education (ordinance text [12]). These are practical referral channels for dossier witnesses, not private causes of action.

---

## 7. Fractured condominiums, rental apartments, and emergency placements — what the law does and does not say

**Found and cited:**
* Condominium conversion notice and tenant protections, RSMo § 448.4-112 [15].
* Broad "owner" and "dwelling unit" definitions for code enforcement, RSMo § 441.500 [18], and receivership authority, § 441.510 [19].
* KCMO permit requirement for every owner of rental property, including converted units, § 34-832 [13].
* KCMO pre-lease disclosure of citations/deficiencies, § 34-848.2 [12][13].
* KCMO emergency housing/relocation assistance tied to a director's vacate/lock/secure order, § 34-869 [13].
* Tenant Bill of Rights' stated (aspirational) support for disclosure of past unit issues and relocation assistance [11].
* Right-to-counsel and Rental Housing Assistance Unit infrastructure [23][12].

**Not found / gap flagged:** This audit found **no Missouri statute or KCMO ordinance that specifically requires disclosure when emergency state/city housing-placement contracts are placed in market-rate buildings**, nor a special licensing regime for "fractured condominium buildings operating as rental apartments" beyond the ordinary condo-conversion, Healthy Homes permit, and property-maintenance rules. Do not invent one. Investigate instead through: (a) the placement contracts themselves and their funding/referral terms; (b) permit and code-case history; (c) condominium declaration/bylaws and unit-owner rentals; (d) MMPA concealment if occupancy mix or emergency-placement status was misrepresented to market-rate tenants [3][6][21]; and (e) fair-housing review if selection criteria differ by protected class (outside this baseline's sources).

---

## 8. Evidence and enforcement checklist (next dossier batches)

1. **KCMO Health Department / Healthy Homes:** permit status and application for 127 W 10th St; inspection reports; code case/citation history for 24 months before each lease; pool/spa permit class, suspension/revocation order, closure notices, reinspection records. Request via 311/Healthy Homes and, if needed, Missouri Sunshine Law request.
2. **Kansas City Clerk:** ordinances/resolutions cited here; any property-specific legislation; Right-to-Counsel implementation reports.
3. **Jackson CountyRecorder / condominium records:** declaration, plats, unit ownership chain, conversion filing, sale certificate under § 448.4-112 [15].
4. **From tenants:** every lease and renewal, all move-in payment receipts and labels, listing screenshots, amenity ads, fee notices, laundry vendor receipts/app terms, 311 complaint numbers and dates, inspection notices, and written repair requests.
5. **Litigation posture:** for habitability, document notice + cure opportunity + duration [8]; for repair-and-deduct, document the six-month clean-record predicate and receipts [2]; for MMPA, document reasonable-consumer reliance and objective damages [21]; for deposit claims, document 30-day return/itemization and inspection notice [1].

---

## Sources

[1]: https://revisor.mo.gov/main/OneSection.aspx?section=535.300 "RSMo § 535.300 (security deposits; effective 8/28/2018)"
[2]: https://revisor.mo.gov/main/OneSection.aspx?section=441.234 "RSMo § 441.234 (repair and deduct; effective 8/28/1997)"
[3]: https://revisor.mo.gov/main/OneSection.aspx?section=407.020 "RSMo § 407.020 (MMPA unlawful practices; effective 8/28/2020)"
[4]: https://www.sos.mo.gov/cmsimages/adrules/csr/current/15csr/15c60-8.pdf "15 CSR 60-8 (AG Unfair Practices rules, current)"
[6]: https://revisor.mo.gov/main/OneSection.aspx?section=407.010 "RSMo § 407.010 (MMPA definitions; effective 5/1/1986)"
[7]: https://law.justia.com/cases/missouri/court-of-appeals/1973/25812-0.html "King v. Moorehead, 495 S.W.2d 65 (Mo. App. 1973)"
[8]: https://law.justia.com/cases/missouri/supreme-court/1984/65048-0.html "Detling v. Edelbrock, 671 S.W.2d 265 (Mo. banc 1984)"
[9]: https://www.kcmo.gov/city-hall/departments/health/environmental-health-services/tenant-information-healthy-homes-rental-inspection-program "KCMO Healthy Homes — Tenant Information"
[10]: https://www.kcmo.gov/city-hall/departments/health/environmental-health-services/landlord-information-supporting-documents-for-healthy-homes-rental-inspection-program "KCMO Healthy Homes — Landlord Information & Supporting Documents"
[11]: https://htv-prod-media.s3.amazonaws.com/files/kc-tenants-bill-of-rights-resolution-1573697486.pdf "KCMO Resolution No. 190934 — Tenants Bill of Rights"
[12]: https://htv-prod-media.s3.amazonaws.com/files/kc-tenants-bill-of-rights-ordinance-1573697472.pdf "KCMO Ordinance No. 190935 (12/12/2019)"
[13]: https://library.municode.com/mo/kansas_city/codes/code_of_ordinances?nodeId=PTIICOOR_CH34HESA_ARTXIXHEREHO_DIV3INEN_S34-869COEMHOREAS "KCMO Code Ch. 34, Art. XIX — Healthy Homes (current)"
[14]: https://www.kcmo.gov/home/showpublisheddocument/12664/638483543244370000 "KCMO Healthy Homes Rules and Regulations"
[15]: https://revisor.mo.gov/main/OneSection.aspx?section=448.4-112 "RSMo § 448.4-112 (condominium conversion tenant rights)"
[16]: https://library.municode.com/mo/kansas_city/codes/code_of_ordinances?nodeId=PTIICOOR_CH34HESA_ARTXVSWBAFA "KCMO Code Ch. 34, Art. XV — Swimming and Bathing Facilities"
[17]: https://www.kcmo.gov/home/showdocument?id=1065 "KCMO Health Department Pool Permit Application"
[18]: https://revisor.mo.gov/main/OneSection.aspx?section=441.500 "RSMo § 441.500 (definitions; nuisance; owner)"
[19]: https://revisor.mo.gov/main/OneSection.aspx?section=441.510 "RSMo § 441.510 (receiver for housing-code violations)"
[20]: https://revisor.mo.gov/main/OneSection.aspx?section=407.110 "RSMo § 407.110 (MMPA civil penalties)"
[21]: https://revisor.mo.gov/main/OneSection.aspx?section=407.025 "RSMo § 407.025 (MMPA private action; effective 8/28/2020)"
[22]: https://ago.mo.gov/get-help/programs-services-from-a-z/consumer-complaints "Missouri AG — Consumer Complaints"
[23]: https://clerk.kcmo.gov/ViewReport.ashx?M=R&N=Text&GID=821&ID=4622409&GUID=B39A408B-EB8C-4FEB-9FEA-DF8E64428BEB&Title=Legislation+Text "KCMO Ordinance 211067 — Tenants' Right to Counsel"
[24]: https://www.kcmo.gov/home/showpublisheddocument/1215/636956988379800000 "KCMO Healthy Homes Tenant FAQs"
[27]: https://revisor.mo.gov/main/OneSection.aspx?section=534.020 "RSMo § 534.020 (forcible entry and detainer)"
[29]: https://revisor.mo.gov/main/OneSection.aspx?section=441.233 "RSMo § 441.233 (lockout and utility interruption)"
