# PROJECT SPECIFICATION: BOARD OF TRADE — LEVEL 127
## The Liminal Horror Investigative Exhibit & Master Design Specification

**Project Codename:** `bot-otherworld-127`  
**Repository:** `Peetbog69/Big-Bad-board-of-trade-of-lofts-expose-`  
**Path:** `06-creative-otherworld-exhibit/DESIGN_SPEC_BOARD_OF_TRADE_OTHERWORLD.md`  
**Core Fusion:** *Silent Hill 3* (PS2 Sanity/Peeling) × *The Stanley Parable* (Narrator Meta-Layer) × *P.T.* (Hallway Loop) × *Amnesia* (Water Monster) × *Quake I E1M3* (Reznor Industrial Drone) × Real Municipal Health & Tenant Receipts  
**Narrator & Lead Writer:** **Robert** (Haughty, dry-witted, increasingly unhinged property custodian narrator)  
**Tone:** Unsettling, Liminal, Tactile Early-2000s Horror with Cheeky Dark Corporate Satire  

---

## 1. EXECUTIVE SUMMARY & HIGH CONCEPT

**"Board of Trade: Level 127"** is an interactive, factual horror experience that reimagines the real-world mold, plumbing failures, and property management neglect of Kansas City's Board of Trade Lofts (127 W 10th St) through the lens of iconic survival-horror masterpieces and fourth-wall-breaking narrative comedy.

Instead of a dry, conventional PDF report, the tenant evidence—including closed maintenance tickets, water heater blowouts, AC condensate leaks, 311 calls, and city health department violations—is presented as an interactive, cursed psychological horror artifact guided by an increasingly desperate Narrator.

### The Creative Formula
* **The Narrator Meta-Layer:** *The Stanley Parable* (Voiced/written in Robert's dry, aristocratic British prose—calmly insisting that everything is fine while Tyler disobeys and finds more structural rot).
* **Sanity & Status Mechanics:** *Silent Hill* (A visible heartbeat/sanity status indicator that degrades as you uncover mold and water damage).
* **Visual Corruption:** *Silent Hill 3* (Norihito Hatakeda's multi-layered dynamic wall peeling, oxblood rust, black mold tendrils, PS2 film grain).
* **Spatial Structure:** *P.T.* (Recursive, looping apartment hallway that rots further on every cycle).
* **Sonic Dread:** *Quake I E1M3* (Trent Reznor's oppressive industrial drone and guttural groans) + *Amnesia* (Unseen wet footsteps and phantom pipe splashing).
* **Atmosphere:** *The Backrooms* (Infinite beige commercial carpets, 60Hz humming fluorescent ballasts, corporate isolation).

---

## 2. THE NARRATOR ENGINE: ROBERT'S DESCENT

The experience is narrated by **Robert**—sounding like a cross between *The Stanley Parable's* British narrator and a high-society property custodian desperately trying to protect the building's 5-star rating:

* **Loop 0 (The Obedient Tenant):**  
  *"When Tyler stepped out of the elevator onto the tenth floor, he immediately admired the exquisite historic craftsmanship. He walked calmly down the hallway toward Apartment 127, taking care not to look too closely at the wallpaper, because Tyler was a good tenant who paid his administrative fees on time."*

* **When the Player Disobeys (Inspecting a Mold Bloom):**  
  *"Tyler stopped. He was looking at the baseboard. 'No, Tyler,' the Narrator said patiently. 'That is not black mold. That is merely an artisanal organic patina deliberately curated by our leasing team. Please proceed to the rent portal.'"*

* **When Sanity Breaks (Otherworld Shift):**  
  *"...Why are you touching the drywall, Tyler? Why does it feel squishy? Tyler, please stop clicking the 311 Health Department report. Tyler. TYLER. The ceiling is NOT collapsing. The groaning sound is simply the building breathing... DO NOT LOOK BEHIND THE WATER HEATER."*

---

## 3. THE SANITY & STATUS HUD (SILENT HILL STYLE)

In the corner of the 4:3 CRT viewport sits the classic **Silent Hill Status Monitor**:
* **Pulse / EKG Line:** Green (Healthy/Compliant) → Amber (Stressed/Damp) → Deep Red Flashing (Sanity Compromised / Black Mold Exposure).
* **Atmosphere Meter:** Measures "Relative Humidity & Portal Gaslighting".
* **Radio Static Indicator:** Emits crackling static whenever an ignored maintenance ticket is within clicking proximity.

---

## 4. THE ENGINE TRIAD: WEBGL vs. SOURCE SDK vs. UNREAL ENGINE 5

| Dimension | WebGL / Web Canvas (Flash-Era CRT) | Source SDK (Hammer Editor / HL2) | Unreal Engine 5 (Nanite & Lumen) |
|---|---|---|---|
| **Vibe & Roots** | Early 2000s Flash / Cursed Shockwave / ARG | Gritty 2004 urban realism (*Cry of Fear*, *Stanley Parable*) | Photorealistic modern horror (*P.T.* recreation, *Layers of Fear*) |
| **Accessibility** | **Instant zero-install play in any web browser** | Mod install / Steam standalone (Source 2013) | Heavy download (PC standalone executable) |
| **Material Magic** | Custom 2D/3D multi-pass canvas shaders | Grungy BSP brushes, custom VMT decals & overlays | Dynamic Nanite mesh displacement & Lumen bounce |
| **Sound Engine** | Web Audio API (procedural 60Hz hum, spatial stereo) | GoldSrc/Source DSP reverberation & soundscapes | MetaSounds procedural audio & spatial convolution |
| **Best Role** | **Phase 1: Public Interactive Web Exhibit** | **Phase 2: Cult Standalone Source Mod Map** | **Phase 3: High-End Cinematic Tech Demo** |

### Strategic Recommendation
1. **Primary Deliverable (Web Exhibit):** Build the core interactive experience as a bespoke, letterboxed 4:3 WebGL/Canvas experience with Robert's voice notes, CRT scanlines, and Hatakeda peeling shaders. Instant sharing, zero barrier to entry.
2. **Expansion Track (Source SDK):** Hammer editor is the literal engine *The Stanley Parable* was born in! Building a `.bsp` map of Board of Trade in Source SDK 2013 is the ultimate homage to Tyler's roots.

---

## 5. RECURSIVE LOOP SEQUENCE (P.T. × STANLEY PARABLE)

* **Loop 0 (The Tour):** Bright, clean, sterile leasing office flyers, cheerful elevator music. Robert introduces the property with aristocratic pride.
* **Loop 1 (The Drip):** A water stain appears on the ceiling. A faint 60Hz hum starts. Robert insists it is an aesthetic water feature.
* **Loop 2 (The Ticket):** Maintenance tablet shows: *Ticket #4829 - "Water pouring from light fixture" - Status: COMPLETED.* Robert praises the efficiency of the maintenance team.
* **Loop 3 (The Bloom):** Black mold tendrils crawl down the walls. Doors rattle violently. Sanity HUD flashes yellow.
* **Loop 4 (The Health Citation):** Amnesia-style splashing footsteps behind locked Unit 504. Official Kansas City Health Department citation manifests pinned to the door with rusty iron nails.
* **Loop 5 (The Otherworld):** Full industrial rust transformation. Floor turns into chain-link grates over an endless void of dripping pipes. Robert's voice drops into deep demonic pitch.

---

## 6. PRODUCTION ASSETS & EVIDENCE INVENTORY

* **Evidence Direct Reference:** `/root/projects/board-of-trade-dossier/`
  * `00-baseline-mo-tenant-law/` — Statutory habitability violations
  * `01-parcels-and-llcs/` — Shell company holding structures
  * `02-relocation-contracts/` — Unfulfilled relocation promises
  * `03-health-and-311/` — Official municipal health inspection logs
  * `04-crime-and-incidents/` — KCPD incident reports
  * `evidence/` — Photographic proof of wall saturation and mold blooms
  * `06-creative-otherworld-exhibit/SILENT_HILL_3_ART_DOSSIER.md` — Milton's 1,175-line SH3 technical reference
  * `06-creative-otherworld-exhibit/BOARD_OF_TRADE_OTHERWORLD_DESIGN_SPEC.pdf` — Printable Master Design PDF

---

## 7. NEXT STEPS & EXECUTION CHECKLIST

1. [x] Complete comprehensive Silent Hill 3 art & technical dossier.
2. [x] Commit and push foundational dossiers to GitHub (`board-of-trade-dossier`).
3. [x] Produce formal Design Specification Document and printable PDF briefing.
4. [ ] Build single-file prototype (`exhibit/index.html`) with Flash-era CRT scanlines, Robert voice narration, and peeling wall shader.
5. [ ] (Source SDK track) Draft the 10th-floor Board of Trade corridor in Hammer `.vmf` format.
