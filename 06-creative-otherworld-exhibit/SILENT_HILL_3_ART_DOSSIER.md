# SILENT HILL 3 — ENVIRONMENT ART & TECHNICAL DOSSIER

**Run:** silent_hill_3_art_dossier
**Subject:** Environment art style of *Silent Hill 3* (Team Silent / Konami Computer Entertainment Tokyo, 2003; PS2, PC)
**Author:** Milton Waddams — Fleet Commander, Boiler Room (Storage B)
**Date:** 2026-12-08 (CST) / 2026-12-09 (UTC)
**Status:** v1.0 — final draft
**Filed to:** `/root/projects/ampersand-fleet-commander/reports/silent_hill_3_environment_art_dossier.md`

**Confidence key used throughout**

| Tag | Meaning |
|---|---|
| `[D]` | Documented — credits, Konami staff essays, *Book of Lost Memories* developer interview, 2002 press interview, in-game options |
| `[S]` | Secondary — wikis, retrospectives, technical write-ups, Digital Foundry |
| `[A]` | Attributed — statements by the team reported second-hand (tweets, fan-recorded Q&A, documentary paraphrase) |
| `[R]` | Reconstruction / analysis — my engineering read of observable behaviour. Treat as a hypothesis with a build recipe, not as a leaked spec |

Where a claim is not tagged, assume `[R]`.

---

## CONTENTS

- 0. Read this first — ten theses
- Executive summary
- Part I — Core aesthetic philosophy and themes (1.1–1.5)
- Part II — Fine art and cinematic lineage (2.0–2.6)
- Part III — Technical architecture and PS2 rendering craft (3.1–3.7)
- Part IV — Environment breakdown by landmark (4.0–4.6)
- Part V — Colour, materials, lighting: the rules (5.1–5.5)
- Part VI — Actionable playbook for modern 3D / Unreal / shader artists (6.1–6.12)
- Part VII — Build checklists (7.1–7.4)
- Appendix A — Source register
- Appendix B — Sampled frame data
- Appendix C — Glossary
- Appendix D — Open questions
- Appendix E — Closing verdict

---

## 0. READ THIS FIRST — THE TEN LOAD-BEARING THESES

1. **SH2 is a game about weight; SH3 is a game about invasion.** SH2's horror is meteorological — fog, damp, mould, water, a town that absorbs you. SH3's horror is biological — heat, blood, tissue, pressure from inside a body you do not control.
2. **The shift is from climate to metabolism.** SH2's surfaces are wet because the air is wet. SH3's surfaces are wet because they are *alive* and exuding.
3. **SH2 asks "what did you do?" SH3 asks "what is happening inside you?"** The environment is no longer a mirror of guilt; it is a sonogram of a pregnancy.
4. **SH3's Otherworld is not a place Heather travels to. It is a process that happens to a building and to her body at the same time.** The transformation is played in real time, on camera, with the player still holding the controller — the single most important art-direction decision in the game `[D]`.
5. **The level design is a chain of containers.** Mall, train car, office block, hospital, amusement park. All are vessels. All are entered. All are found to contain the wrong thing.
6. **The technical signature is a layer stack, not a polygon count.** Base surface + grime + organic overlay + emissive blood + grain. The PS2 could not run a shader, so the look was built out of multi-pass blends and texture animation `[D]`/`[R]`.
7. **The film grain is a narrative instrument, not a filter.** It starts almost invisible and rises as Heather approaches Silent Hill, because she has not yet recovered her memories `[D]`.
8. **Every surface must look like it has a history of damage, not a style of damage.** SH3's rust is not "post-apocalyptic"; it is municipal neglect plus biological contamination.
9. **The modern takeaway is a corruption system, not a prop kit.** You do not build SH3 by buying rusty pipes. You build it by making every material in the game respond to one global scalar.
10. **The HD remaster is the control experiment.** It raised resolution and lost the game. Grain, fog scaling and texture cohesion were the atmosphere, not the models `[S]`.

---

## EXECUTIVE SUMMARY

*Silent Hill 3* (2003) is the point where Team Silent stopped treating the Otherworld as a place and started treating it as a **medical event**. Directed by Kazuhide Nakazawa, art-directed by Masahiro Ito, scored and produced by Akira Yamaoka, written by Hiroyuki Owaku, with the graphics engine and the Otherworld transformation effects programmed by Norihito Hatakeda, the game rebuilds the series' visual language around flesh, rust, heat and blood `[D]`.

Three things separate its environment art from its predecessor:

- **A deliberately "dirty" material doctrine.** Where SH2 used blue-grey damp, plastic sheeting and hospital whites, SH3 uses oxblood, oxidised iron, mustard-yellow paint, mould green and pitch black. The base world is drained and olive-brown; the Otherworld is a near-black field lit by saturated red-orange mid-tones and a handful of blown-out highlights (measured; see §6.1).
- **Real-time transformation as spectacle.** The office-block shift and the subway-to-sewer shift happen live, with moving walls, crawling texture overlays and Heather in visible pain. Hatakeda's credit is literally "Another World Evil Effect Program" `[D]`.
- **A body-horror thesis.** Heather is a teenage girl carrying a god; the architecture is repeatedly read as a uterus, a birth canal, a ward, a womb with the wrong contents. The game's own staff framed the plot around the fact that "a male protagonist can't be the mother of God" `[D]`.

Artistically the game sits at the intersection of **Francis Bacon** (flesh as paint, the scream as a shape), **Joel-Peter Witkin** by way of **Jacob's Ladder** (the body as specimen on a table), **David Lynch** (industrial hum, red drapery, portals hidden in domestic objects), **Hans Bellmer** (dismembered dolls, ball joints, mannequins) and **Hieronymus Bosch** (hell as an instrument-filled garden) `[D]`/`[A]`/`[S]`.

Technically it is a late-PS2 masterclass in doing more with less: 480i, 4:3, no programmable shaders, 4 MB of embedded framebuffer memory, 128–256 px textures, and a look that still reads as "next-gen" twenty years later because the *composition* of layers, light and grain is correct.

For modern artists, the actionable core is in §7: a single global `Corruption` scalar driving a four-layer master material, a vertex-breathing function, a decal-based contamination pass, a flashlight-and-practical lighting rig, and a post stack that crushes blacks, desaturates the mids and adds luminance-dependent grain.

---

# PART I — CORE AESTHETIC PHILOSOPHY & THEMES

## 1.1 The pivot from SH2: from damp to visceral

SH2 and SH3 are usually described as "fog game" and "rust game". That is true but shallow. The real difference is **where the wetness comes from**.

In SH2, moisture is atmospheric. Fog condenses on everything; wallpaper sags; the hotel carpet is damp; the hospital has plastic sheeting because the building leaks. The horror is *seepage* — guilt soaking upward through a building. The palette is blue-grey, green-grey, bone, with red used sparingly as a wound.

In SH3, moisture is **secreted**. Walls do not look damp because the air is humid; they look wet because they are tissue. Blood does not stain; it *pools and crawls*. The building does not leak; it **bleeds**. The palette is oxblood, iron oxide, mustard, mould, and black.

| Dimension | *Silent Hill 2* (2001) | *Silent Hill 3* (2003) |
|---|---|---|
| Climate | Cold, wet, foggy, still | Hot, close, airless, humming |
| Dominant surface | Damp plaster, plastic sheeting, standing water, rust blooms | Raw flesh, weeping rust, peeling paint, blood film, tile grout |
| Palette | Blue-grey, green-grey, bone, muted red | Oxblood, orange-brown, cadmium yellow, mould green, black |
| Monster logic | Psychosexual symbols, restraint, silhouette | Visceral bodies, mouths, limbs, exposed organs |
| Architecture | Domestic and civic buildings, decayed but legible | Commercial and institutional interiors turned inside out |
| Camera | Fixed, voyeuristic, long lenses | Closer, handheld-feeling, more tracking |
| Sound | Dissonant ambient, silence as pressure | Industrial drone, metal impacts, breathing |
| Fear model | Dread that accumulates | Assault that repeats |
| Protagonist relation | The town judges James | The town *gestates* Heather |

`[R]` for the table as a synthesis; individual claims are supported below.

The design consequence: **SH3's environments must look like they are in pain.** Not sad. Not abandoned. In pain. Every surface needs a direction of stress — a stretch, a tear, a swelling, a seep.

## 1.2 Why the body: Heather, birth, and bodily autonomy

Owaku's scenario is, in his own words, about the birth of a god *and* about a young woman's independence `[A]`. The *Book of Lost Memories* interview records the blunter version of the same idea: a male protagonist "can't be the mother of God" `[D]`.

That single line organises the entire art direction:

- **The body is the level.** Heather is impregnated, monitored, hunted and eventually "delivered". The game's spaces mirror gestation: the mall's escalators descend into a pit; the subway is a throat; the underpass is a canal; Brookhaven's Otherworld is explicitly read by fans and critics as uterine `[S]`; the final church is a delivery room with a congregation.
- **Autonomy is the stake.** Heather's lines are consistently about ownership of her own body and her own memory ("I don't really feel like eating and drinking stuff from an alternate reality" `[S]`). The environment violates that ownership physically: walls touch her, blood follows her, mirrors show a different body.
- **Pain is shown, not implied.** In SH3 the Otherworld shift visibly hurts Heather — she doubles over, clutches her head, screams `[S]`. The transformation is not a cut; it is an injury.
- **Valtiel is the midwife.** The hooded, gas-mask-faced attendant appears at shifts, turning valves, dragging bodies, positioning Heather. He is the only figure who treats the environment as machinery `[S]`.
- **Claudia is the client.** The antagonist wants the birth; the environment is her delivery suite.

Art-direction consequences:

1. **Scale must be foetal.** Corridors are tight, ceilings low, doorways slightly too small; the camera is often at chest height, so lintels press down.
2. **Openings must read as orifices.** Drains, vents, mail slots, coin returns, elevator shafts, bath overflows. Anything round and dark is an invitation and a threat.
3. **Every threshold must cost something.** The player should feel the building resist being entered and resist being left.

## 1.3 Claustrophobia as a technical discipline

SH3 is the most interior game in the original trilogy. The IGN interview at E3 2002 makes the design intent explicit: Heather is "just trapped into a strange place", and because of that, "more of the game takes place" in the alternate world `[D]`.

That produces a set of hard spatial rules `[R]`:

- **Corridor width 1.6–2.4 m.** Wide enough for the fixed camera to frame Heather and one monster; narrow enough that a second monster is a crisis.
- **Ceiling height 2.4–3.0 m**, with beams, ductwork and hanging lamps eating the top 40 cm. The upper third of the frame is always occupied.
- **Sightline length 8–20 m maximum indoors.** Long views are reserved for the mall atrium, the subway platform, the carousel and the church — and each of those long views is a *threat* view, not a relief view.
- **Doors as punctuation.** Every door is a cut, a loading opportunity, and a change in air pressure. SH3 uses door transitions to reset the player's sense of direction.
- **The camera is a cage bar.** Fixed cameras crop the frame so that exits are frequently off-screen or at the edge, which converts architecture into a blind spot.

## 1.4 The "alive architecture" doctrine

This is the central documented statement of intent. At E3 2002, Nakazawa demonstrated a bathroom whose walls and bathtub were overlaid with a second texture layer resembling "blood vessels, like a microscopic view of capillaries under your skin", and described the goal as making players feel "as if the world around them is alive" and "swallowed up by this other world" `[D]`.

IGN's own note on the demo is unusually precise and worth preserving: the second layer was "very well-matched to the resolution of the other textures in the environment" and gave "a striking impression of blood coursing through the walls around you" `[D]`.

Three lessons follow, and they are the whole game:

1. **The overlay must match the base texture's grain.** A crisp modern vein texture over a soft PS2 wall reads as a decal. SH3's flesh layers share the base's blur, contrast and scale.
2. **The layer is animated, not static.** It pulses, crawls, creeps along a mask. Motion is what makes it read as tissue rather than wallpaper.
3. **The overlay is not everywhere.** It concentrates at edges, corners, seams, drains and damage — the places where a body would bleed.

Nakazawa also said the effect was "still a very light load on the processor" and that they might add more layers over time `[D]`. That is the engineering tell: the look is cheap per-surface and expensive only in *authoring*.

## 1.5 The thematic role of consumerism

The mall is the thesis statement. SH3 opens in **Central Square Shopping Center**, a three-floor, five-department-store, twenty-six-outlet American mall with a Happy Burger, a surf shop, a hat shop, a bakery and a coffee chain `[S]`. It is banal, fluorescent, wipe-clean and corporate.

Then it becomes a slaughterhouse.

The point is not "consumerism is bad". The point is that **the mall is already a body-processing plant**: it ingests people, moves them along escalators, feeds them, clothes them, and excretes them into a subway. When the Otherworld arrives, the metaphor becomes literal — the escalators descend into an open pit where the entrance used to be, the walls turn to meat, the food court smells like an abattoir `[S]`/`[R]`.

This is the most transferable idea in the game for environment artists: **choose a building whose real function is already bodily, then exaggerate that function until it becomes horror.** A mall digests. A hospital treats. An office processes. A fairground manufactures joy on demand. SH3 simply lets each building do what it already does, but honestly.

---

# PART II — FINE ART & CINEMATIC LINEAGE

## 2.0 The lineage map

```
FRANCIS BACON ──► flesh as paint, the scream as a shape, the figure in a cage
      │
      ├──► Masahiro Ito (creature + background design, art director SH2/SH3)
      │
JOEL-PETER WITKIN ──► the body as specimen, morgue tableaux, surface damage
      │
      └──► JACOB'S LADDER (1990) ──► grimy subway, hospital, flicker, half-faces
                                   │
                                   └──► SH3: Hazel Street Station, Brookhaven

DAVID LYNCH ──► industrial drone, red drape, portal in a domestic object
HANS BELLMER ──► dolls, ball joints, rearranged limbs ──► mannequins, mascots
BOSCH ──► hell as an instrument-filled garden ──► Otherworld clutter
CARAVAGGIO ──► chiaroscuro, violent sacred tableaux ──► chapel paintings
```

`[D]` for Bacon, Jacob's Ladder and Bosch (sources in Appendix A); `[A]` for the Caravaggio reference; `[R]` for the arrows — influence is not authorship.

## 2.1 Francis Bacon (1909–1992)

**What is documented.** Masahiro Ito names Bacon among his artistic inspirations and has repeatedly cited him as a favourite `[S]`/`[A]`. Takayoshi Sato, CGI director on SH1/SH2, said the team looked at Bacon's work `[A]`. Ito has explicitly identified the mouth of **Flesh Lip** and **Mandarin** as derived from the central figure of Bacon's *Second Version of Triptych 1944* `[A]`. The recurring mouth/ear/eye photographs in Hilltop Center and Brookhaven are, in Ito's own explanation, "Alessa's shrieking insanity", with the bleeding ear meaning "Alessa's conscious is mad" `[A]`.

**What Bacon actually gives you, technically:**

- **The smear.** A face is not deformed by geometry; it is deformed by *dragging the paint*. In 3D terms: directional blur of albedo and normal, stretched along a vector, anchored to a feature (mouth, eye, jaw).
- **The cage.** Bacon habitually frames a figure with a thin geometric structure — a rail, a box, a hanging light. The figure is isolated, lit hard, and surrounded by void.
- **The meat slab.** Bacon's carcasses are hung, lit, and treated with the same tenderness as his popes. Flesh is a material with a grain direction.
- **The triptych.** Three panels = three beats = three angles on one body. SH3's cutscene language (three shots of the same horror) is triptych editing.

**How SH3 uses it in environment art:**

- Rooms are composed as **one lit object in a cage of dark**. The office corridor with a single flickering fluorescent and a chair is a Bacon composition.
- **Meat is architecture.** Hanging carcasses, gurneys with organ masses, the "Insane Cancer" heaps. The environment is allowed to contain literal butchery, not just stains.
- **The mouth motif** recurs as a graphic: photographs of mouths, the meat-grinder mouth of the Glutton, the split mouth of the Closer. A single repeated shape across props and creatures is a cheap, powerful cohesion device.

**Take this:** one focal horror per frame, isolated by hard light; directional smear on flesh; a repeated graphic motif (mouth) across unrelated assets.
**Not this:** painterly abstraction for its own sake. SH3 is always *legible* horror; you can identify the object before you are disgusted by it.

## 2.2 Joel-Peter Witkin (1939– )

**What is documented.** Witkin is not, as far as I can find, cited by name by the SH3 team. The documented chain is indirect and stronger for it: the team cites **Jacob's Ladder** `[D]`, and *Jacob's Ladder* famously quotes Witkin — the legless man in the cage is a direct restaging of a Witkin photograph `[S]`.

**What Witkin gives you:**

- **The specimen table.** Bodies arranged on tables, gurneys and slabs, photographed flat and clinical, often from above.
- **Surface damage as subject.** Scars, prosthetics, masks, amputations — the *texture* of a body that has been worked on.
- **The theatrical morgue.** Velvet, fruit, masks and medical hardware in the same frame; sacred composition applied to taboo content.
- **Even, sourceless light.** Witkin's tableaux are lit like altarpieces, not like crime scenes.

**How SH3 uses it:**

- The **bathtub corpse** in Hilltop Center: a body strung up with flesh-like cords, connected to the bathtub and the shower heads — a Witkin arrangement, discovered by players twenty years later `[S]`.
- The **meat gurney** and the hospital's specimen clutter.
- The **mirror room**: a body (Heather) staged in front of a mirror, the reflection doing something the body is not.
- The **morgue-like lighting** of Brookhaven: cold overhead, no fill, everything slightly over-exposed at the centre.

**Take this:** arrange bodies as furniture; light them like altarpieces; let the clinical framing do the work.
**Not this:** gore for spectacle. Witkin's power is stillness and composition; SH3's corpses are mostly *still*.

## 2.3 David Lynch

**What is documented.** Lynch is a standard critical reference for the series (industrial sound, dream logic, American banality with a stain underneath) `[S]`. SH3's specific debt is more atmospheric than cited.

**What Lynch gives you:**

- **The drone.** A continuous low industrial hum under everything (Eraserhead). Silence is not empty; it is *pressurised*.
- **The red drape.** Curtains, carpet, upholstery — deep saturated red as a sign that a room is a stage.
- **The portal in a domestic object.** A radiator, a wardrobe, a television, a bathtub. The supernatural enters through plumbing and furniture, not through a gate.
- **Dream architecture.** Rooms that are larger inside than outside; corridors that return; a familiar building with one impossible wing.
- **The mundane American interior.** Wood panelling, drop ceilings, fluorescent tubes, a coffee pot. Horror is a *stain* on the ordinary.
- **Dark wood and heavy drapery.** Panelled offices, velvet curtains, upholstered booths — materials that absorb light and make a room feel *upholstered*, like the inside of a coffin.

**How SH3 uses it:**

- **Portals are ordinary.** The elevator, the bathtub, the mirror, the subway car. Each is a normal object that becomes a door.
- **The office is Lynchian.** Hilltop Center's dropped ceilings, beige partitions, dance studio and auto-parts shop are pure Americana; the horror is that the building keeps its furniture while its walls become meat.
- **Red as stage.** The church's drapery, the chapel's carpet, the carousel's canopy.
- **The hum.** Yamaoka's sound design is a Lynch drone with metal and breath on top.

**Take this:** put the portal in a plumbing fixture; keep the furniture; use red as theatrical signifier, not as "danger colour".
**Not this:** surrealism for confusion's sake. SH3's spaces are *navigable*; the dream logic is in the transitions, not in the floor plan.

## 2.4 *Jacob's Ladder* (Adrian Lyne, 1990)

**What is documented.** Owaku, asked about influences at E3 2002, named Stephen King and **Jacob's Ladder** `[D]`. Ito has also cited the film for background and creature design `[S]`.

**What the film gives you:**

- **Municipal grime.** Subway tiles, turnstiles, yellowed fluorescents, gum-blackened platforms, steam.
- **Clinical decay.** Hospitals with too much light and no warmth; corridors that are clean and wrong.
- **Flicker as metronome.** Fluorescent stutter as a rhythm of dread.
- **Half-faces and head-shake.** The body violating its own silhouette.
- **The cold-open ordinary world.** A man on a subway, going home, among people who will not look at him.

**How SH3 uses it:**

- **Hazel Street Station** is the most direct quotation in the game: tiled walls, turnstiles, a platform, a train that nearly kills Heather, a descent into an underpass `[S]`.
- **Brookhaven Hospital** repeats the film's clinical palette — white tile, green paint, stainless steel — then corrupts it.
- **Flicker** is used as a transition cue: lights stutter before a shift.
- **The train** is the film's subway car turned into a monster container.

**Take this:** set horror in a municipal interior; use fluorescent flicker as a clock; keep the ordinary world ordinary for as long as possible.
**Not this:** rubble and apocalypse. SH3's horror world is *maintained* — someone is still changing the bulbs.

## 2.5 Hans Bellmer (1902–1975)

**What is documented.** Ito's named influences are Bacon, Horst Janssen and Magdalena Abakanowicz `[S]`. Bellmer is an analytical lens, not a cited source `[R]`.

**What Bellmer gives you:**

- **The doll as anatomy.** Ball joints, sockets, interchangeable limbs, a body that is a construction kit.
- **Domestic scale.** Bellmer's dolls are doll-sized; the horror is that they are *furniture-sized human*.
- **Photographic staging.** The doll is photographed in rooms, on beds, in corners — environment and body in the same composition.
- **The gaze.** Eyes, lenses, holes; the doll looks back.

**How SH3 uses it:**

- The **mannequin storeroom** in Hilltop Center, where a mannequin's head falls off when you turn your back `[S]`.
- The **doll in the wheelchair** near the bloody bathtub `[S]`.
- **Robbie the Rabbit** and the other mascots (Kathy the Kitty, Huey the Horse, Dawn the Duck): oversized plush bodies with fixed faces, which is Bellmer by other means `[S]`.
- The **Closer** and **Insane Cancer**: bodies assembled from parts, with the parts still at human scale.

**Take this:** fragment the silhouette; keep the parts domestic; stage the doll in a real room.
**Not this:** obvious "creepy doll" tropes. SH3's dolls are quiet props, not jump-scare machines. The horror is that they are *where a child would leave them*.

## 2.6 Two wildcards: Bosch and Caravaggio

**Bosch.** A 2024 retrospective on SH3's art direction argues that *The Garden of Earthly Delights* shaped the game's surreal, deformed body structures, particularly the hell panel's instruments and hybrid anatomies `[S]`. Whether or not the citation is exact, Bosch is the right reference for **clutter as cosmology**: the Otherworld is full of *things* — hooks, cages, wheels, pipes, meat — arranged with the dense, indifferent logic of a hell panel.

**Caravaggio.** The Making of documentary describes a designer studying Western religious art, including Caravaggio, for the chapel paintings and stained glass `[A]`. The transferable device is **chiaroscuro with violence**: a single hard source, deep shadow, a sacred subject doing something terrible, and red as the only saturated colour.

**Take this:** populate the Otherworld with *instruments*, not just gore; light sacred spaces like Caravaggio and let the content be obscene.

---

# PART III — TECHNICAL ARCHITECTURE & PS2 RENDERING CRAFT

## 3.1 The machine, and why it matters to the art

*Silent Hill 3* shipped on PlayStation 2 in 2003 and on PC later the same year. The PS2 is a fixed-function machine:

- **Emotion Engine** CPU at ~294 MHz, 32 MB RDRAM.
- **Graphics Synthesizer** at ~147 MHz with **4 MB of embedded DRAM** used as framebuffer and texture cache, and a very wide internal bus (~48 GB/s) `[S]`.
- **No programmable pixel or vertex shaders.** Everything is multi-pass fixed-function blending: modulate, add, subtract, alpha blend, alpha test, CLUT (paletted) textures `[S]`.
- **480i output, 4:3.** SH3 has no progressive-scan mode; it is a 480i title `[S]`. The PC port defaults to 640×480 and exposes separate display and texture resolution settings `[S]`.

Those constraints produced the look, not despite them but *because* of them:

1. **4 MB of framebuffer memory** forces low resolution and small textures. Detail has to come from value contrast and repetition, not from resolution.
2. **No shaders** means "material" is a *sequence of passes*. A wall is not one PBR surface; it is a stack of blended draws.
3. **480i** means interlace flicker, which the film grain masks beautifully. The grain is not only mood; it is a dithering and anti-flicker strategy `[R]`.
4. **Fixed-function lighting** means the drama comes from placement, colour and falloff — not from advanced BRDFs. This is why SH3 still looks good: the lighting *composition* is excellent.

## 3.2 The team and the engine

Credits, from the official staff list `[D]`:

| Role | Name |
|---|---|
| Director | Kazuhide Nakazawa |
| Art Director & Creature Designer | Masahiro Ito |
| Sound Director / Producer | Akira Yamaoka |
| Program Director | Yukinori Ojima |
| Scenario Writer | Hiroyuki Owaku |
| **Graphic Engine Program** | **Norihito Hatakeda** |
| **Another World Evil Effect Program** | **Norihito Hatakeda** |
| Shadow Program | Hayato Fukushima |
| Effect Program | Hayato Fukushima, Naoto Oshima |
| Camera Program | Makoto Hiura |
| Character Modeling & Facial Motion | Shingo Yuri, Minako Asano, Sachiko Sugawara |
| Monster Design & Modeling | Masahiro Ito, Jun Inoue, Takashi Ito, Kazuhide Nakazawa |
| Background Design & Modeling | Yasunori Kanetake and team |
| Lighting | Masami Naito, Hidetomo Nishiura, Takayoshi Tanaka, Harumi Murakami |

Notes:

- Hatakeda built the base engine for SH2 and SH3, reportedly alone and without holidays, and it is the reason both games have cast shadows and self-shadowing `[S]`. Ito has said that without him the engine "wouldn't have had any cast shadows and self shadows" `[A]`.
- The existence of a **separate credit for "Another World Evil Effect Program"** is the single most useful fact in this dossier: the transformation was treated as a *named system*, not as a one-off scripted sequence `[D]`.
- The final game was rebuilt from scratch in about **ten months**, with a team of roughly **forty** `[S]`/`[D]`. That schedule explains the production strategy: heavy reuse of SH2's engine and asset grammar, aggressive texture recycling, and a small number of hero effects executed at very high quality.
- Character faces were animated in-engine specifically so that pre-rendered movies would not be needed; Owaku felt prerendered cutscenes "disrupt the flow" `[D]`. The environment therefore had to hold up in close-up, in-engine, in the same shot as the characters.

## 3.3 The layer stack: how a PS2 "shader" was built

The E3 2002 demo is the documented proof of the technique: a second texture layer, resembling capillaries, composited over walls and objects, animated, at a resolution matched to the base `[D]`.

Reconstructed as a pass list `[R]`:

```
PASS 0  BASE        albedo × vertex colour × light          (modulate)
PASS 1  DETAIL      tiling grime / noise, 50% modulate       (modulate ×2)
PASS 2  ORGANIC     vein / flesh overlay, alpha from mask    (alpha blend)
PASS 3  EMISSIVE    blood glow / burn, additive              (add)
PASS 4  SPECULAR    wet sheen, additive, view-dependent      (add)
PASS 5  SHADOW      projected shadow map, multiplicative     (subtract)
PASS 6  POST        full-screen grain, blur, tint            (framebuffer)
```

Why this matters to a modern artist: **this is exactly a layered material in Unreal or Blender.** The PS2 version is just a manual, per-pass execution of what a shader graph does automatically. If you author SH3's look as four layers (base, grime, organic, emissive) plus one mask that drives the organic and emissive layers, you are reproducing the original pipeline's *logic*, not just its appearance.

Key properties of the original stack `[R]`:

- **The mask is spatial, not uniform.** The organic layer does not fade in everywhere at once; it grows from a source (a drain, a crack, a wound, a touched object) along a noise field, respecting surface edges.
- **The organic layer shares the base's blur and contrast.** This is why it reads as *under* the skin rather than *on* it. Modern ports break this by using a sharp 2K vein texture.
- **The emissive layer is small and hot.** Blood glow occupies a few percent of the frame; it is not a global red wash. This matches the measured frames: mean luminance stays low, and the saturated reds are a minority of pixels (§6.1).
- **Specular is view-dependent and wet.** The flashlight produces a moving hotspot on organic surfaces; dry rust does not. The distinction between wet and dry is carried almost entirely by specular response, not albedo.

## 3.4 The Otherworld transition: shot-by-shot

This is the signature effect. What is documented:

- The office-building shift and the subway-to-sewer shift are **real-time**, not cutscenes `[D]`.
- Hatakeda did "all the effects that have to do with the real-time shifts to the otherworld and the moving walls" `[D]`.
- The effect was built around images of **Alessa's burns, fire and blood**, and represents "the intense suffering that Alessa endured as a result of her burns" `[D]`.
- The shift is accompanied by Heather's physical pain `[S]`, and often by Valtiel turning a valve `[S]`.
- The walls "move" — geometry is displaced, not just retextured `[D]`.

What follows is my reconstruction of the sequence as played `[R]`, with the documented anchors marked. It is written as a buildable timeline because that is how a modern team would implement it.

**Beat 0 — Trigger (0.0 s).** Player interacts with a hero object: a bathtub tap, a valve, a mirror, a wall. Input is soft-locked. Camera begins a slow push-in or a slow orbit. `[R]`

**Beat 1 — Air change (0.0–0.8 s).** Practical lights stutter and drop out one by one; the ambient bed drops a fifth; a sub-bass swell begins; Heather's breathing becomes audible. The room gets *hotter* in colour temperature terms — shadows go brown, highlights go amber. `[R]`

**Beat 2 — Surface death (0.4–1.6 s).** The base albedo desaturates and darkens. Grime pass intensifies. Specular broadens as if a film of fluid has appeared. `[R]`

**Beat 3 — The crawl (1.0–3.0 s).** The organic layer alpha-ramps in along a noise mask seeded at the trigger object. Veins thicken; the mask edge is soft and irregular; the layer scrolls and pulses at ~0.5–1 Hz. `[D]` for the layer; `[R]` for the timing.

**Beat 4 — The walls move (1.5–4.0 s).** Wall vertices displace: panels bow outward, frames rack, the ceiling sags, door openings narrow. Some surfaces scale toward the player. Dust and flakes fall. `[D]` for moving walls; `[R]` for the parameterisation.

**Beat 5 — Fluid (2.0–5.0 s).** Blood decals appear along seams, corners and floor-wall junctions, then spread. Puddles form under gravity. Drips become persistent emitters. `[R]`

**Beat 6 — Geometry swap (3.0–5.0 s).** Props fade or are replaced; doors seal; new corridors become navigable; the room's collision changes. The player's map is now wrong. `[R]`

**Beat 7 — Post pulse (3.0–6.0 s).** Grain ramps up, exposure drops, a red-orange tint enters the shadows, a soft blur pulse runs once, chromatic aberration nudges at the edges. `[R]` (the grain and blur are documented as general techniques `[D]`/`[S]`; the exact ramp is inferred.)

**Beat 8 — Release (5.0–7.0 s).** Input returns. The camera settles. The room is now Otherworld, and it is *quiet* again — the horror is that the new state is stable. `[R]`

Two important clarifications:

- **SH3 does not do the film's literal peeling.** The 2006 film's Darkness transition used cloth simulation and fractal-driven peeling (BUF) `[S]`. SH3's "peeling" is a *read* produced by texture-layer replacement, alpha masks, vertex displacement and falling flakes. Do not build cloth-sim peeling and call it SH3.
- **The effect is a system, not a video.** Modders have reportedly been able to isolate and enable the effect in other rooms `[S]`, which is consistent with a per-room effect object driven by global state rather than a baked animation.

## 3.5 Shadows, flashlight, and the geometry of fear

SH3's shadow work is the reason the game reads as a generation ahead of its contemporaries.

- **Cast shadows and self-shadowing** on characters and environment, from a shadow-map style pipeline `[S]`.
- **The flashlight is a shadow-casting spot**, not a fake decal. The cone is tight, the falloff is hard, and the shadow of Heather's own body and weapon moves across walls.
- **Practicals cast too.** Ito has specifically credited Hatakeda and Fukushima with the effect of **window-blind shadows** overlaying a room `[A]` — the striped-light look that defines the game's interiors.
- **Shadow resolution is low and the edges are soft**, which is stylistically correct: hard, crisp modern shadows read as "game engine", soft low-res shadows read as "film print".

Lighting rules that follow `[R]`:

1. **One shadow-casting dynamic light at a time.** In SH3 that is usually the flashlight; everything else is baked or non-shadowing.
2. **Shadows are the negative space of the composition.** Rooms are built so that the shadow of a window frame, a blind, a fan or a chain-link fence falls across the player's path.
3. **The flashlight must be slightly wrong.** Its temperature is cool relative to the sodium/fluorescent practicals, so the beam reads as *clinical* against the room's *sick* warmth.
4. **Self-shadowing is mandatory.** Heather's arm, gun and hair must occlude the beam; that is 50% of the immersion.

## 3.6 The image pipeline: grain, blur, exposure, saturation

SH3's post stack is deceptively simple and is the most-copied, least-understood part of the look.

**Grain / noise.**
- Exposed in the PC version as a **"Noise Effect" toggle** in the extra options `[S]`. It is a full-screen filter, not a texture on surfaces.
- **It is narrative.** Ito: the noise is "very slight at the beginning and increases as Heather gets closer to Silent Hill"; in SH2 noise expressed James's delusions, while in SH3 the early absence is because Heather has not recovered her memories `[D]`.
- **It is fine-grained.** Community comparisons note SH3's grain is smaller and subtler than SH2's — "smaller, finer noise grains" `[S]`. At 480i this grain is roughly one to two pixels; at 1080p it must be scaled by screen height, not by pixel count.

**Blur.**
- In the Otherworld Brookhaven, the game layers Gaussian blur with high saturation and deliberate over-exposure to create a "blur-bleed" — "as if the red is oozing out of the environment" `[S]`.
- The blur is not a depth-of-field substitute. It is a *material* effect: blood and light smear at the edges of the frame.

**Exposure.**
- Highlights are allowed to blow out (measured highlights in the Brookhaven Otherworld frame reach `#EBD192` against a dark field). This is the "over-exposed fluorescent" look.
- Blacks are crushed to near-zero (a large fraction of pixels at `#000000`). The image is high-contrast, low-key, with very little mid-tone information.

**Saturation.**
- The base world is desaturated (measured mean saturation ~0.06 in the real-world mall and station frames).
- The Otherworld is saturated in a narrow band: reds and oranges only (mean saturation 0.26–0.32 in the blood/Otherworld frames), while greens and blues stay muted.

**What the remaster got wrong.** Digital Foundry and others note that raising resolution without rescaling the grain, fog and blur destroys the cohesion: the grain was doing the work of blending low-res elements into a single image `[S]`. This is the strongest evidence that SH3's look is a *post-process + texture-cohesion* achievement, not a modelling achievement.

## 3.7 Production economics: what the look cost

`[R]`, inferred from the schedule and the hardware:

- **Texture sizes 128–256 px** for most surfaces; 512 for hero props and faces. Memory is the binding constraint.
- **Tiling and mirroring** everywhere: corridors reuse a small set of wall panels, flipped and re-lit.
- **Decals do the storytelling.** Posters, graffiti, blood, stains, warning signs and photographs are decals or small quads; they are cheap and they carry the narrative.
- **Fixed or semi-fixed cameras** act as culling and composition devices. SH3 tracks more than SH2 but still cuts on doors and corners.
- **Load rooms** are disguised as corridors, stairwells and elevator rides; the elevator is both a load and a story beat.
- **One hero effect per location.** The mall has the escalator pit; the office has the bathtub shift; the hospital has the mirror; the park has the carousel. Everything else supports it.

This is the production lesson for a modern team with a hundred times the budget: **spend on one transformation per level and make every other surface support it.**

---

# PART IV — ENVIRONMENT BREAKDOWN BY LANDMARK

Each entry follows the same template: **function in the arc → space grammar → measured palette → materials → lighting → set dressing → hero shot → failure mode.** Measured palettes are sampled from reference frames (Appendix B); treat the hexes as relative guidance, not colour-managed truth.

## 4.0 Site matrix

| Site | Narrative function | Dominant palette | Light sources | Signature material | Signature effect |
|---|---|---|---|---|---|
| Central Square Shopping Center | Ordinary world; first contamination | Sage/olive grey, then oxblood | Fluorescent grids, skylights, signage | Polished tile, chrome, vinyl, plate glass | Escalator pit; flesh walls |
| Hazel Street Station / Underpass | Descent; the city as throat | Near-black, sodium amber, bile green | Sodium vapour, failing fluorescents, train headlights | Glazed tile, concrete, steel, standing water | Train near-miss; tunnel shift |
| Hilltop Center | The banality of evil; the body invaded | Beige/olive, then rust and blood | Office fluorescents, exit signs, steam | Drop ceiling, carpet tile, chain-link, laminate | Real-time office shift; bathtub |
| Brookhaven Hospital | The institution as womb | Clinical white/green, then red-orange | Overhead surgical, flickering tubes | Tile, stainless steel, enamel, plastic | The mirror room |
| Lakeside Amusement Park | Nostalgia weaponised | Dusk amber, candy red, then black-red | Fairground strings, floodlights, sunset | Painted wood, fibreglass, tinsel, plush | Borley mansion; carousel horses |

## 4.1 Central Square Shopping Center

**Function.** The tutorial and the thesis. Heather falls asleep in a Happy Burger, wakes into a nightmare of the park, wakes again into the mall, meets Douglas, and is then hunted through it. The mall is the last "normal" space in the game, and it is destroyed twice: once by the Otherworld, once by the plot.

**Space grammar.** Three floors, five department stores, roughly two dozen smaller outlets, connected to a subway station beneath the bottom floor `[S]`. Atrium voids, escalators, mezzanine railings, long straight runs of shopfront glass. It is the only location in the game with *long sightlines and vertical voids* — which is why the Otherworld's escalator pit works: the architecture's own circulation system becomes a hole.

Named tenants that matter for dressing `[S]`: Happy Burger, Helen's Bakery, Allie's Ice Cream, Cafe Paradise Noon, Ruby Coffee Company, Royal Grill, Natalie Shoes, Blue Marine Surf Shop, Boutique Marguerite, Cosmetic Angel, My Bestsellers, Watch Christopher, Silver Ring House, Sunshine Princess, White Town, News Boy, Natural Shop, Fancy Goods, Key of Beauty, Lila's Accessories, Purple Side, Orangefield, Bert's Hat, Gate Keeper, Chinese Restaurant.

**Measured palette.**

| Frame | Mean luminance | Mean saturation | Dominant hexes |
|---|---|---|---|
| Real-world mall (`Mall2`) | 48.7 / 255 | 0.057 | `#A0AB8D`, `#687358`, `#444C35`, `#12140B` |
| Otherworld food court (`HappyBurger`) | 38.8 / 255 | 0.229 | `#A64028`, `#762817`, `#521D10`, `#290E08` |

The real mall is a **drained sage-green**, lit by cold fluorescent grids with a few hot highlights. It is not warm, not inviting, and not blue — it is the colour of a photocopier room. The Otherworld mall keeps the same value structure but swaps the hue family to **brick red and dried blood**, with the highlights going orange rather than white.

**Materials.**

| Surface | Albedo | Roughness | Notes |
|---|---|---|---|
| Polished floor tile | `#8C8F82` with `#D8D6C8` grout | 0.18–0.30 | Wet-look specular; reflections faked with a blurred cubemap or a second floor pass |
| Shopfront glass | near-black with `#3A4038` tint | 0.05–0.12 | Smudges; handprints; taped paper |
| Chrome and stainless | `#A8AAA4` | 0.20–0.35 | Metallic 1.0; the only genuinely "clean" material in the game |
| Vinyl seating | `#6B3A2A` | 0.45–0.60 | Cracks, tape repairs, gum |
| Formica counter | `#C9BFA6` | 0.35–0.50 | Cigarette burns, knife scars |
| Otherworld flesh wall | `#6A2A22` base, `#8E3B2C` veins | 0.15–0.35 | Wet specular; pulsing emissive under-layer |
| Otherworld floor | `#2A0C08` | 0.10–0.25 | Puddles; reflective blood film |

**Lighting.** Cold fluorescent grids at ~6500 K with a slight green spike; signage as coloured accents (red, cyan, amber); skylights as blown-out white rectangles. After the shift: most practicals die, the remaining ones go amber and flicker, and the only stable light is the fire exit signs and the flashlight.

**Set dressing.** Shopping bags, strollers, mannequins, sale signage, a wheelchair, food trays, a mop bucket, payphones, a fountain, potted palms, security cameras. The mundane detail is the point: the mall must look *operational* before it looks dead.

**Hero shot.** The atrium, seen from the second-floor railing: escalators descending into a black pit, a single fluorescent still burning, blood running down the handrail, Heather small in the frame.

**Failure mode.** Making the mall "abandoned" too early. SH3's mall is not derelict; it is *interrupted*. The lights are on, the muzak is playing, the sale signs are up, and there is a corpse in the food court.

## 4.2 Hazel Street Station & Underpass

**Function.** The descent. Heather leaves the mall, enters the subway, and the game's palette goes from retail to infrastructure. The station is where the city becomes a machine, and the underpass is where the machine becomes a digestive tract.

**Space grammar.** A B2 concourse with turnstiles, tiled corridors, stairwells, a platform, and a train `[S]`. Long, low, tiled volumes; repeated columns; a ceiling plane interrupted by cable trays and signage. The platform edge is the first true *void* in the game. The underpass beyond is narrower, wetter, with standing water, grated floors and service doors; it leads to a construction site and then to Hilltop Center `[S]`.

**Measured palette.**

| Frame | Mean luminance | Mean saturation | Dominant hexes |
|---|---|---|---|
| Station concourse (`Heather at hazel street station`) | 42.0 / 255 | 0.066 | `#484639`, `#5F5949`, `#323229`, `#0F110A` |
| Bloody passage (`BloodyPassage`) | 67.5 / 255 | 0.320 | `#BE5B46`, `#BA3425`, `#D9977B`, `#420C0A` |
| Underpass (`Undepass3`) | 15.1 / 255 | 0.058 | `#533227`, `#23100D`, `#180806` |

The station is **olive-brown and almost colourless**; the passage is the game's most saturated red frame; the underpass is nearly black. That is a three-step value plan: neutral → hot → void. Use it.

**Materials.**

| Surface | Albedo | Roughness | Notes |
|---|---|---|---|
| Glazed wall tile | `#B9B7A4` with dark grout | 0.22–0.35 | Grout lines are the detail; grime collects in them |
| Concrete | `#6E6A5E` | 0.75–0.90 | Form-tie holes, rebar stains, efflorescence |
| Painted steel | `#3E4A42` | 0.55–0.75 | Chipped to rust at edges and bolts |
| Stainless handrail | `#9EA09A` | 0.25–0.40 | Fingerprints; the only polished thing at eye level |
| Standing water | near-black | 0.02–0.08 | Reflects the practicals; ripples are a cheap animated normal |
| Blood film | `#5A0F0C` | 0.05–0.15 | Wet, thin, follows gravity and grout lines |

**Lighting.** Sodium vapour (2000–2200 K) on the platform, failing fluorescents in the corridors, the train's headlights as a hard white key, emergency exit green as the only cool accent. The underpass is lit by whatever survives — a single cage lamp, a work light on a tripod, the flashlight.

**Set dressing.** Timetables, adverts, vending machines, turnstiles, litter, a discarded shoe, a payphone, maintenance carts, cable spools, warning tape, floodlights, scaffolding, a cement mixer, rebar bundles.

**Hero shot.** The platform, wide: Heather at the edge, the tunnel black, a single sodium lamp, the rails shining, and the headlight of the train arriving as a white dot that becomes the whole frame.

**Failure mode.** Over-lighting. The station's power is the *darkness between* the lamps. If every tile is readable, the train has nowhere to come from.

## 4.3 Hilltop Center

**Function.** The office block is where the game states its thesis about banality. Heather cuts through it on the way home, discovers a building full of ordinary work — a dance studio, an interiors showroom, an auto-parts shop — and then a bathtub drags her into the Otherworld `[S]`. It is also where Vincent appears, in a room labelled "Green Ridge Mental Health Clinic" `[S]`.

**Space grammar.** A six-storey office block with five explorable floors `[S]`: reception, corridors of small suites, a dance studio with mirrors, a furniture showroom, a parts shop and office, storerooms, stairwells. Ceilings are dropped; corridors are 1.8–2.2 m; the plan is a grid, which makes the Otherworld's distortions legible — you can feel the grid being bent.

**Measured palette.**

| Frame | Mean luminance | Mean saturation | Dominant hexes |
|---|---|---|---|
| Otherworld corridor (`Hilltop2`) | 24.6 / 255 | 0.133 | `#8D6733`, `#521E0B`, `#3E0B05`, `#000000` |
| Otherworld room (`Shadows3`) | 33.7 / 255 | 0.172 | `#793222`, `#5A2A21`, `#3F1B12`, `#0A0201` |
| Bloody tables (`Bloody tables`) | 42.0 / 255 | 0.111 | `#644E33`, `#4A2C1B`, `#A2926C`, `#100905` |

The real-world Hilltop is beige, olive and fluorescent white. The Otherworld is **rust-brown with a mustard key** — `#8D6733` is the signature "sodium-on-rust" highlight that separates SH3's Otherworld from SH2's blue-grey hospital.

**Materials.**

| Surface | Albedo | Roughness | Notes |
|---|---|---|---|
| Drop-ceiling tile | `#C6C2B2` | 0.85–0.95 | Water stains, sag, missing tiles showing ductwork |
| Commercial carpet tile | `#5A5B4A` | 0.90–1.00 | Patterned to hide stains; the pattern is the tell |
| Laminate desk | `#8A7A62` | 0.40–0.55 | Edge chip, coffee rings, keyboard wear |
| Painted drywall | `#B7B3A2` | 0.80–0.90 | Scuffs at 1 m height, handprints at door frames |
| Chain-link | `#7A7A72` | 0.45–0.60 | Alpha-tested; casts a grid shadow |
| Rusted steel | `#6B3A1E` | 0.70–0.85 | Blotchy, not edge-worn; rust blooms from bolts and welds |
| Otherworld flesh | `#7A2E22` | 0.20–0.35 | Wet; veins; slow pulse |

**Lighting.** Office fluorescents in 600×600 troffers, exit signs, a few desk lamps, window light through blinds (the striped-shadow motif `[A]`). After the shift: the troffers fail, the emergency lights survive, steam and dust become visible in the beam, and the corridor is lit by the flashlight plus one distant amber source.

**Set dressing.** Photocopiers, water coolers, filing cabinets, ergonomic chairs, dance-studio mirrors and barres, fabric swatches, mannequins, a bath with a corpse wired to the shower heads `[S]`, a doll in a wheelchair `[S]`, the "mouth / ear / eye" photographs `[S]`.

**Hero shot.** The dance studio after the shift: a wall of mirrors, one of them cracked, the barre casting a long shadow, and the reflection of a room that is slightly wrong.

**Failure mode.** Making the office "industrial" too early. The horror only works if the building is recognisably a place where someone had a job. Keep the motivational poster. Keep the mugs.

## 4.4 Brookhaven Hospital & the Mirror Room

**Function.** The pilgrimage. Heather reaches Silent Hill, enters the hospital looking for Leonard, and the game's body horror becomes institutional. Brookhaven is where the series' hospital language (SH2's Brookhaven, SH1's Alchemilla) is pushed from "derelict" to "pregnant".

**Space grammar.** Wards, reception, a doctor's lounge, operating rooms, stairwells, a 3F storeroom `[S]`. Long tiled corridors with a handrail at 0.9 m; doorways with frosted glass; the plan is a loop with a locked centre. The Otherworld version is *organic*: walls have a blood-soaked, pulsing appearance, and doors and floors are sometimes obscured by the environment `[S]`.

**Measured palette.**

| Frame | Mean luminance | Mean saturation | Dominant hexes |
|---|---|---|---|
| Otherworld ward (`BrookhavenOtherworld`) | 63.1 / 255 | 0.260 | `#AE7233`, `#8B3A15`, `#EBD192`, `#2A0D07` |
| Mirror room (`Halo on the mirror`) | 32.2 / 255 | 0.152 | `#7F4E20`, `#472914`, `#381F0F`, `#180E07` |
| Meat gurney (`MeatGurney`) | 20.1 / 255 | 0.114 | `#623325`, `#480A07`, `#140A08` |

Note the **blown highlight** `#EBD192`: the Otherworld hospital is over-exposed at its light sources. That is the "blur-bleed" the game uses to make red feel like it is oozing out of the walls `[S]`.

**Materials.**

| Surface | Albedo | Roughness | Notes |
|---|---|---|---|
| Hospital tile | `#C8CBBE` | 0.20–0.30 | Grout black; a green band at 1.2 m |
| Painted ward wall | `#7E8B7A` (institutional green) | 0.70–0.85 | Scuffed; handprints; beds pushed against it |
| Stainless steel | `#9BA09A` | 0.25–0.40 | Gurneys, trays, sinks, elevator doors |
| Enamel | `#D6D3C4` | 0.30–0.45 | Chipped to black iron |
| Plastic sheeting | translucent white | 0.15–0.30 | Wrinkles; condensation; the SH2 carry-over |
| Otherworld membrane | `#6E1E18` | 0.10–0.25 | Wet, translucent, veined; SSS-like scatter |
| Blood | `#4A0A08` to `#8E1A12` | 0.05–0.15 | Layered: old brown, fresh red, thin wash |

**Lighting.** Cold surgical overheads, flickering tubes, the green of exit signs, the red of the Halo of the Sun. In the Otherworld the practicals are overwhelmed by a diffuse red-orange bounce, as if the room itself is the light source. The mirror room is lit by a single source behind the player, so the mirror is the brightest object.

**The Mirror Room (3F storeroom).** Documented behaviour `[S]`: Heather enters, the door locks, and the mirror shows the room covered in black tendrils; the tendrils crawl into the sink in the reflection and then emerge from the sink on Heather's side; blood spreads across the floor, walls and ceiling; the reflection is drenched while Heather remains clean; then the reflection freezes and the room is Otherworld.

This is the best single set piece in the game for a modern artist to study, because it is **pure environment storytelling with no monster**: a prop, a reflection, a fluid simulation, a state change. It also encodes the theme — the body in the mirror is not yours.

**Hero shot.** Heather small in the frame, facing the mirror; the reflection already blood-soaked; the real room still clean; the sink beginning to overflow.

**Failure mode.** Gore everywhere. The mirror room works because of the *difference* between the two rooms. If both sides are bloody, there is no horror.

## 4.5 Lakeside Amusement Park

**Function.** The endgame. Nostalgia is weaponised: a seaside park at dusk, a haunted house ride, a carousel of skinned horses, a roller coaster, and a church. It is the only exterior in the game with *colour* — sunset amber, candy red, string lights — which makes the descent into the church feel like a curtain closing.

**Space grammar.** A gate, a midway of shuttered concessions, the Borley Haunted Mansion, the Happy Carousel, the Mountain Coaster track, and the church `[S]`. Open sky at dusk; long views across the park; then the compression of the dark ride and the church interior. The park is the game's only true *outdoor* set piece, and it uses horizon and silhouette.

**Measured palette.**

| Frame | Mean luminance | Mean saturation | Dominant hexes |
|---|---|---|---|
| Borley interior (`77 amuzement park borley haunted mansion 1`) | 47.5 / 255 | 0.059 | `#524D3A`, `#3A3225`, `#AAA591`, `#0A0806` |
| Otherworld park (`SH3Otherworld`) | 42.6 / 255 | 0.087 | `#6E4F43`, `#40231C`, `#BA9C8C`, `#0B0403` |

Borley is **dust-brown and desaturated**, lit by practicals in the ride. The park Otherworld is a dusty rose-brown — less saturated than the hospital, because the horror here is *distance* and *silhouette*, not texture.

**Materials.**

| Surface | Albedo | Roughness | Notes |
|---|---|---|---|
| Painted ride wood | `#8C3B2A`, `#C9A227` | 0.50–0.70 | Paint over paint; chips reveal earlier colours |
| Fibreglass mascot | `#D8CFC0` (Robbie), `#C94A3A` (accents) | 0.35–0.55 | Scuffed, grimy, one eye cracked |
| Tinsel / string lights | emissive | — | Warm bulbs; a few dead |
| Carousel horse | `#B98A7A` (skinned), `#C9BFA6` (bone) | 0.25–0.40 | Wet; exposed muscle; painted saddle remains |
| Church stone | `#6B6455` | 0.80–0.95 | Soot, damp, candle wax |
| Stained glass | saturated red/blue/amber | 0.10–0.20 | Emissive; the only blue in the game |

**Lighting.** Sunset as a broad amber key; fairground strings as practicals; floodlights on the coaster; candles and stained glass in the church. The Borley interior is lit by the ride's own sequence — a lamp that lights the next tableau, then dies.

**Set dressing.** Ticket booth, turnstiles, popcorn cart, plush toys (Robbie the Rabbit, Kathy the Kitty, Huey the Horse, Dawn the Duck `[S]`), a Ferris wheel silhouette, a calliope, mirrors in the funhouse, a "Danny" mannequin, warning signage ("pregnant and weak-hearted people" advised not to enter; children under eight accompanied `[S]`), a spiked ceiling, red mist.

**Hero shot.** The carousel at dusk: horses mid-gallop, one of them skinless and watching, the canopy lights on, Heather on the platform, the church dark behind.

**Failure mode.** Making the park "creepy" with clown imagery. SH3's park is *sad* before it is scary: chipped paint, dead bulbs, wet seats. The horror is that it is still trying to be fun.

## 4.6 Interstitial: Daisy Villa Apartments

Short but load-bearing. Heather comes home, finds Harry dead in his chair, follows a blood trail to the roof, and confronts Claudia `[S]`. The apartment is the game's only *domestic* interior: wallpaper, a kitchen, a sofa, a TV, a bathroom. The blood trail is the level design — it converts a home into a diagram of violence, and it is the moment the player understands that the game will not spare them.

Art note: the apartment should be the warmest room in the game, and the blood should be the only saturated thing in it. Warmth is the setup; the trail is the punchline.

---

# PART V — COLOUR, MATERIALS, LIGHTING: THE RULES

## 5.1 What the frames actually measure

Fourteen reference frames were sampled (Appendix B for raw data): resize to 160 px wide, median-cut quantise to eight colours, report share, mean luminance and mean saturation. Caveats: frames are wiki captures, likely emulator output at 640 px, not colour-managed; use them for **relative** relationships, not absolute colour matching.

| Frame | Scene | Mean lum (0–255) | Mean sat (0–1) | Top colours |
|---|---|---|---|---|
| `Mall2` | Real-world mall | 48.7 | 0.057 | `#A0AB8D`, `#687358`, `#444C35`, `#000000` |
| `HappyBurger` | Otherworld food court | 38.8 | 0.229 | `#A64028`, `#762817`, `#521D10`, `#290E08` |
| `Heather at hazel street station` | Station concourse | 42.0 | 0.066 | `#484639`, `#5F5949`, `#323229`, `#0F110A` |
| `BloodyPassage` | Bloody corridor | 67.5 | 0.320 | `#BE5B46`, `#BA3425`, `#D9977B`, `#420C0A` |
| `Undepass3` | Underpass | 15.1 | 0.058 | `#533227`, `#23100D`, `#180806`, `#030101` |
| `Hilltop2` | Otherworld office | 24.6 | 0.133 | `#8D6733`, `#521E0B`, `#3E0B05`, `#000000` |
| `Shadows3` | Blind-shadow corridor | 33.7 | 0.172 | `#793222`, `#5A2A21`, `#3F1B12`, `#0A0201` |
| `Bloody tables` | Blood-soaked room | 42.0 | 0.111 | `#644E33`, `#4A2C1B`, `#A2926C`, `#100905` |
| `BrookhavenOtherworld` | Otherworld ward | 63.1 | 0.260 | `#AE7233`, `#8B3A15`, `#EBD192`, `#2A0D07` |
| `Halo on the mirror` | Mirror room | 32.2 | 0.152 | `#7F4E20`, `#472914`, `#381F0F`, `#180E07` |
| `MeatGurney` | Corpse on gurney | 20.1 | 0.114 | `#623325`, `#480A07`, `#140A08`, `#050101` |
| `GrossTub` | Bloody bathtub | 18.6 | 0.040 | `#000000` (39%), `#1B130B`, `#392D1F`, `#AF9B79` |
| `Borley` (mansion interior) | Dark ride | 47.5 | 0.059 | `#524D3A`, `#3A3225`, `#AAA591`, `#0A0806` |
| `SH3Otherworld` | Otherworld park | 42.6 | 0.087 | `#6E4F43`, `#40231C`, `#BA9C8C`, `#0B0403` |

**Five findings.**

1. **The game is darker than it feels.** Mean luminance sits between 15 and 68 out of 255. Most frames are 20–45. SH3 is a low-key image with a few hot highlights; the "brightness" players remember is contrast, not exposure.
2. **The base world is olive, not blue.** The real mall and station average `#A0AB8D` and `#484639` — sage, khaki, drain-green. The series' blue-grey reputation comes from SH2; SH3's "normal" is institutional green.
3. **The Otherworld is not a red wash.** The dominant colour in most Otherworld frames is still near-black or dark brown; saturated red and orange occupy maybe 10–25% of the frame. The red is an *accent*, which is why it reads as blood rather than as a filter.
4. **Flesh is desaturated.** The flesh walls measure as `#6E4F43` / `#BA9C8C` — dusty rose-brown, not crimson. Saturating flesh to `#C02020` makes it read as paint.
5. **Highlights are warm and blown.** The brightest values are `#EBD192`, `#D9977B`, `#AAA591` — warm whites, not neutral. SH3's specular highlights sit at the amber end.

## 5.2 The six-colour system

A production palette derived from the measurements and the art direction `[R]`. Ratios are by screen area in a typical Otherworld corridor.

| Role | Hex | Share | Use |
|---|---|---|---|
| Pitch | `#070505` | 45–60% | Shadow, voids, underside of everything |
| Dried blood / oxblood | `#4A0A08`, `#7A1A12` | 15–20% | Walls, floor film, fabric, rust shadows |
| Oxidised iron | `#6B3A1E`, `#8C4A22` | 10–15% | Metal, pipes, door frames, grates |
| Mustard / cadmium | `#A8791F`, `#C9A227` | 5–8% | Sodium light, warning paint, old signage, highlight bounce |
| Mould green | `#4A5240`, `#6B7256` | 3–6% | Tile, institutional paint, damp concrete, exit signs |
| Bone / warm white | `#C9BFA6`, `#EBD192` | 2–4% | Blown highlights, teeth, tile under direct light, paper |

Rules:

- **Never let red exceed ~25% of the frame.** The moment it does, the image reads as "red level" rather than "bloody room".
- **Keep the greens grey.** A saturated green turns the scene into *Aliens*. Mould green must sit near-neutral.
- **Use mustard as light, not paint.** Most of the yellow in SH3 is sodium light bouncing off rust; if you paint surfaces yellow, the scene goes jaundiced.
- **One warm white per frame.** The eye needs a single "clean" value to anchor the darkness. In SH3 it is usually a blown fluorescent, a specular hit on wet blood, or Heather's skin.

## 5.3 Material taxonomy

Twelve surfaces cover 90% of the game. Values are for a modern PBR authoring pass that targets the SH3 look.

| # | Surface | Albedo range | Roughness | Metallic | Normal strength | Key detail |
|---|---|---|---|---|---|---|
| 1 | Painted plaster / drywall | `#B7B3A2`–`#8E8A7A` | 0.80–0.92 | 0 | 0.25–0.45 | Scuffs at hand height; hairline cracks at corners |
| 2 | Wallpaper | `#8A7A62`–`#6B5A46` | 0.75–0.88 | 0 | 0.15–0.30 | Peeling at seams; water stains bloom from ceiling |
| 3 | Glazed tile | `#C8CBBE` | 0.18–0.30 | 0 | 0.20–0.35 | Grout is darker and rougher; grime in the grout |
| 4 | Concrete | `#6E6A5E` | 0.78–0.92 | 0 | 0.50–0.80 | Form-tie holes; rebar bleed; efflorescence |
| 5 | Rusted steel | `#6B3A1E` | 0.72–0.88 | 0.0–0.25 | 0.45–0.65 | Blotchy blooms at bolts and welds; flaking edges |
| 6 | Painted steel | `#3E4A42` | 0.55–0.72 | 0.1–0.3 | 0.20–0.35 | Chips reveal rust; wear on edges and handles |
| 7 | Stainless | `#9BA09A` | 0.22–0.38 | 1.0 | 0.05–0.15 | Smudges, scratches, fingerprints |
| 8 | Glass | `#1A1F1C` tint | 0.04–0.12 | 0 | 0.02–0.08 | Smudge, dust, taped paper, bullet holes |
| 9 | Blood (film) | `#4A0A08`–`#8E1A12` | 0.05–0.15 | 0 | 0.10–0.20 | Thickness variation; dark rim; wet specular |
| 10 | Blood (pool) | `#2A0504` | 0.02–0.06 | 0 | 0.00–0.05 | Mirror-like; ripples; scum at edges |
| 11 | Flesh membrane | `#7A2E22` | 0.15–0.30 | 0 | 0.30–0.50 | Veins, pores, wet sheen, slow pulse |
| 12 | Rot / mould | `#4A5240` | 0.85–0.95 | 0 | 0.40–0.60 | Grows from water sources; fuzzy edge |

**The wet/dry law.** SH3's surfaces are either *wet* (roughness 0.05–0.35, specular broad and strong, albedo darker and more saturated) or *dry* (roughness 0.70–0.95, specular weak, albedo lighter and chalkier). There is almost nothing in between. The contrast between the two is the material signature.

Practical test: render a wall with uniform roughness 0.6 and it will look like a modern game. Render it with a wet/dry mask driven by gravity, contact and damage, and it will look like SH3.

## 5.4 Lighting rules

1. **One key, no fill.** Every space has a single dominant source and *no* ambient fill beyond a very low bounce. Contrast ratios of 1:8 to 1:30.
2. **Light from a practical.** If a room is lit, there is a visible fixture. No invisible keys. This is why the environments feel real: you can always point at the lamp.
3. **Warm fixtures, cool flashlight.** Practicals 2000–3200 K (sodium, tungsten); fluorescents 5000–6500 K with a green spike; flashlight ~4800 K so it reads as clinical against the room.
4. **Shadows do the composition.** Place a blind, a fan, a chain-link fence, a railing or a hanging lamp so its shadow crosses the player's path.
5. **Flicker is a metronome.** Use it before shifts, during combat, and to mark damaged fixtures. Never flicker everything at once.
6. **Blacks are black.** Do not lift shadows to show detail. Detail in shadow comes from specular, not from ambient.
7. **Over-expose the source.** Windows, fluorescent tubes and fire are allowed to clip. This is the "blown highlight" that makes the image feel filmed.
8. **Bounce is red.** In the Otherworld, the fill (what little exists) is red-brown, as if the walls are the light source.
9. **Fog is a wall, not weather.** Indoors, fog is thin and used to catch beams; outdoors, fog is a distance limiter that hides the horizon.
10. **The flashlight is a character.** It leads, it lags, it shakes, it dies. Its cone is the player's only reliable information.
11. **Light the props, not the room.** A single lit object in a dark room beats a lit room with objects.
12. **Never light for readability first.** Light for the shot; then place a practical that justifies readability.

Reference values for a modern engine (UE5 defaults, physical units):

| Fixture | Type | Intensity | Temperature | Notes |
|---|---|---|---|---|
| Flashlight | Spot | 1,200 lm | 4,800 K | Inner 18°, outer 34°, 22 m, source radius 0.5 cm |
| Office troffer | Rect | 500 lm | 6,500 K | 60×60 cm; slight green tint `#E6FFE8` |
| Sodium street | Spot/point | 1,000 lm | 2,000 K | Strong amber; flicker on 10% of units |
| Exit sign | Emissive + point | 60 lm | 5,200 K green | The only cool accent in many rooms |
| Desk lamp | Point | 300 lm | 2,800 K | Warm pool; casts a hard shadow |
| Fire / candle | Point | 150 lm | 1,800 K | Flicker noise 3–7 Hz |

## 5.5 Post-process rules

1. **Grain is luminance-dependent.** More grain in the mids, less in the blacks, a little in the highlights. A flat grain layer looks like a filter; a luminance-shaped grain looks like film.
2. **Grain is resolution-independent.** Size it in screen-height units (~0.0015–0.0025 × height), not in pixels, and step it at 24 fps.
3. **Blacks crush, whites clip.** Lift/gamma/gain: lift −0.02 to −0.04, gamma 1.02–1.05, gain 0.95–0.98.
4. **Desaturate the mids.** Global saturation 0.85–0.92, with a red-orange push in the shadows and a slight green pull in the highlights.
5. **Bloom is small and warm.** Threshold high enough that only clips bloom; radius wide; intensity low.
6. **Chromatic aberration is a whisper.** 0.1–0.25 px at 1080p; more at the edges than the centre.
7. **Vignette is structural.** 0.25–0.45, shaped to the 4:3 frame if you are imitating the original.
8. **No auto-exposure.** Lock the exposure per room; let the player's eye adapt, not the camera.

---

# PART VI — ACTIONABLE PLAYBOOK FOR MODERN 3D / UNREAL / SHADER ARTISTS

This part is a build spec `[R]`. It assumes Unreal Engine 5.x, but the maths ports to Unity HDRP, Blender/EEVEE or a custom renderer.

## 6.1 Rendering philosophy and project settings

- **Do not use Lumen for this look.** SH3's lighting is baked, contrasty and cheap. Use baked/stationary lighting with a single dynamic shadow-casting flashlight. Lumen's bounce will fill the shadows and kill the 1:30 contrast.
- **Disable auto-exposure.** Fixed EV per room, tuned by eye.
- **Frame at 4:3 or 16:9 with a 4:3 safe area.** The original is 4:3; if you ship 16:9, compose for a 4:3 centre and let the sides be darkness.
- **Lock to 30 fps** for the "film" feel, or 60 with a 30 fps post-step for grain.
- **Anti-aliasing: FXAA or TSR with low history.** Heavy TAA smears grain and makes the image look digital.
- **Shadow quality: low resolution, soft.** 512–1024 maps with a wide filter; crisp 4K shadows destroy the look.
- **Texture filtering: trilinear, no anisotropic above 4×.** SH3's surfaces blur with distance; that blur is part of the mood.

## 6.2 The master material: four layers and one mask

**Layer stack (top to bottom in the graph):**

```
[Mask]  Creep (noise + height + global Corruption)
   │
   ├── Layer 0  BASE       albedo, normal, roughness (dry)
   ├── Layer 1  GRIME      tiling dirt, 2 scales, roughness modulation
   ├── Layer 2  ORGANIC    flesh/vein albedo + normal, wet roughness
   └── Layer 3  EMISSIVE   blood glow / burn, additive, pulse
```

**Parameters (Material Parameter Collection `MPC_SH3`):**

| Parameter | Range | Purpose |
|---|---|---|
| `Corruption` | 0–1 | Global Otherworld state; drives mask, emissive, wetness |
| `CreepSpeed` | 0–1 | 0.03–0.12; how fast the organic layer crawls |
| `PulseRate` | 0–2 Hz | 0.5–1.0; heartbeat |
| `Wetness` | 0–1 | Global specular boost |
| `GrainAmount` | 0–0.1 | Post-process |
| `FlashlightOn` | 0/1 | Light + material response |

**Blend maths:**

```hlsl
float  creep   = CreepMask(uv, wpos, Corruption);
float3 baseCol = BaseAlbedo * GrimeTint(uv);
float3 orgCol  = FleshAlbedo * lerp(1.0, 1.25, Pulse());
float3 col     = lerp(baseCol, orgCol, creep);
col           += EmissiveBlood * creep * Pulse();
float  rough   = lerp(BaseRough, 0.22, creep * Wetness);
float  metal   = lerp(BaseMetal, 0.0, creep);
```

**Why it works:** the creep mask is the *only* thing that changes between worlds. You author one material and one scalar; every wall, floor and prop can be corrupted independently by a per-actor `Corruption` offset (a scalar parameter or a vertex-colour channel), which is exactly how the original reads: some surfaces turn before others.

## 6.3 The Creep mask (the core function)

```hlsl
// 3-octave value noise; replace with UE's Noise node if you prefer
float fbm(float2 p)
{
    float v = 0.0, a = 0.5;
    for (int i = 0; i < 4; i++) { v += a * ValueNoise(p); p *= 2.03; a *= 0.5; }
    return v;
}

float CreepMask(float2 uv, float3 wpos, float corruption, float heightBias)
{
    // 1. Domain-warped noise so the edge is organic, not a circle
    float2 warp = float2(fbm(uv * 3.1 + 7.7), fbm(uv * 3.1 - 2.3));
    float  n    = fbm(uv * 4.0 + warp * 0.6 + _Time.y * 0.03);

    // 2. Height gradient: corruption climbs from the floor, or down from the ceiling
    float  h    = saturate(wpos.z / 300.0);           // 0..1 over 3 m
    float  bias = lerp(h, 1.0 - h, heightBias);       // choose direction per room

    // 3. Threshold moves with corruption; the noise makes the edge ragged
    float  edge = lerp(1.25, -0.25, saturate(corruption * 1.15 - bias * 0.35));
    float  m    = saturate((n * 0.65 + bias * 0.35 - edge) * 6.0);

    // 4. Tighten the edge; keep a soft halo for the "wet" transition
    return smoothstep(0.0, 1.0, m);
}
```

Tuning notes:

- `* 6.0` controls edge hardness. 3–4 is a soft, bloody bloom; 8–10 is a hard, peeling edge.
- The domain warp is what stops the mask looking like a gradient. Do not skip it.
- Animate at 0.02–0.05 UV/s. Faster reads as "magic"; slower reads as "growth".
- Feed `corruption` from a timeline (0→1 over 3–5 s) or from proximity to a source actor.

## 6.4 Moving walls: vertex breathing (WPO)

SH3's walls physically move `[D]`. The modern equivalent is World Position Offset, driven by the same `Corruption` scalar.

```hlsl
// amplitude in cm; frequencies in 1/m
float3 WPO(float3 wpos, float3 n, float corruption, float t)
{
    float slow = sin(wpos.z * 0.35 + t * 0.7) * sin(wpos.y * 0.9 - t * 0.5);
    float fast = sin(wpos.x * 1.7 + t * 1.3) * 0.25;
    float amp  = (3.0 + 5.0 * corruption) * corruption;    // 0..8 cm
    return n * ((slow + fast) * amp);
}
```

Rules:

- **Amplitude 2–8 cm.** More than 10 cm and the collision stops matching the visuals.
- **Frequency 0.3–1.2 per metre.** High frequency looks like jelly; low frequency looks like breathing.
- **Only move walls, not floors.** Floors that move cause motion sickness and break navigation.
- **Move along the normal**, not in world space, so corners pinch and panels bow.
- **Add a second, slower layer** (0.1 Hz) for the "settling" of the building.

## 6.5 Decals and contamination

- **Use deferred decals** with DBuffer normal + roughness so blood changes the specular, not just the colour.
- **Budget:** 30–50 visible decals per room; 0.4–3 m in size; 2–4 per 4 m of wall.
- **Layer order:** old stain (brown, rough) → fresh film (red, glossy) → thin wash (translucent, very glossy) → drips (vertical streaks with gravity).
- **Angle fade 0.2–0.4** so decals do not tile across corners.
- **Height-blend the edges** with the wall's normal map; a decal with a hard edge reads as a sticker.
- **Drive decal opacity with `Corruption`** so blood appears during the shift, not before.
- **Drips are meshes, not decals.** A thin card with an animated opacity mask and a wet specular reads better than a projected streak.

## 6.6 Flesh and wetness

- **Subsurface profile:** radius 2–4 cm, scatter 0.3–0.5, a dusty pink `#B98A7A`; keep it subtle. SH3's flesh is not translucent jelly; it is *wet leather*.
- **Specular:** clearcoat 0.6–1.0 on wet flesh; roughness 0.15–0.30; a broad, soft highlight.
- **Normal:** veins as a *height* feature (0.3–0.5 strength), not as painted lines. The vein should catch the flashlight.
- **Pulse:** drive a small emissive (0.02–0.05) and a 2% scale WPO at 0.6–1.0 Hz. The player should *feel* it more than see it.
- **Colour:** `#7A2E22` base, `#8E3B2C` veins, `#4A0A08` deep crevices, `#C9A227` fat. Avoid pure red.

## 6.7 Lighting rig spec

Per room:

1. **Bake** all static geometry and practicals (stationary, shadowed).
2. **One dynamic spot** attached to the camera/character (flashlight), shadow-casting, with a light function texture for the lens pattern and a slight animated noise on the cone edge.
3. **Practical lights** as emissive meshes + small point/rect lights; 10% of them flicker with a curve (0.2–0.8 s random hold).
4. **A single "cheat" bounce** — a low-intensity red-brown point light in the room's centre, no shadows, intensity 5–15 lm — to keep the flesh from going black.
5. **Sky/ambient:** near-zero indoors (0.02–0.05); outdoors, a dusk HDRI at 0.1–0.3 with exponential height fog.

Shadow settings:

- Flashlight: dynamic, 1024 map, bias 0.4, contact shadow 0.02 m, softness 2–4.
- Practicals: static/stationary, 512 maps.
- Characters: self-shadow on, two-sided off, hair cards cast shadows.

## 6.8 Post-process stack

Order matters: exposure → bloom → tonemap → colour grade → grain → vignette → chromatic aberration.

| Stage | Setting | Value |
|---|---|---|
| Exposure | Manual EV100 | 7.5–9.0 depending on room |
| Bloom | Intensity | 0.35–0.60 |
| Bloom | Threshold | 0.9–1.2 (physical units: ~1.0) |
| Tonemap | ACES or filmic | Crush blacks, roll highlights |
| Colour grade | Lift | −0.03 |
| Colour grade | Gamma | 1.03 |
| Colour grade | Gain | 0.97 |
| Colour grade | Saturation | 0.86–0.92 |
| Colour grade | Shadows tint | `#1A0A06` |
| Colour grade | Highlights tint | `#FFF0D6` |
| Grain | Amount | 0.035–0.07 |
| Grain | Size | 1.1–1.6 px at 1080p (scale by height) |
| Grain | Colour | 5–15% per-channel |
| Grain | Temporal | Step at 24 fps |
| Vignette | Intensity | 0.25–0.45 |
| Chromatic aberration | Max | 0.15–0.25 px |
| Motion blur | Off | — |
| DoF | Off / very subtle | — |

**Grain implementation in UE5:** a post-process material sampling a hash of `(UV * ScreenSize / GrainSize, floor(Time * 24))`, converted to luminance and multiplied by a mid-tone weight (`4 * l * (1 - l)`), added in linear space before the tonemapper or as a screen blend after. Do not use the built-in "Film Grain" post-process without scaling it; it is tuned for 1080p and will disappear at 4K.

## 6.9 Camera and movement

- **FOV 55–65°** horizontal; SH3's fixed cameras are roughly normal-lens.
- **Height 1.4–1.6 m**, slightly below Heather's eye line, so ceilings press down.
- **Fixed or semi-fixed cameras** for corridors: place cameras at corners, let the player walk out of frame, cut on doors.
- **Handheld micro-shake** on the flashlight and camera (0.2–0.5° at 0.3 Hz) — never on cutscenes.
- **Dutch angle 2–5°** in Otherworld rooms; 0° in the real world.
- **Slow push-ins** during transitions; the camera should feel like it is being pulled.

## 6.10 Performance budget (1080p30)

| Item | Budget |
|---|---|
| Base pass | 3.5 ms |
| Shadows (1 dynamic + baked) | 2.5 ms |
| Post (grain, bloom, grade) | 1.8 ms |
| Translucency (blood, fog) | 1.0 ms |
| Total | < 11 ms, leaving 5 ms headroom |
| Visible decals | 50 |
| Dynamic lights | 1 shadow-casting + 8 unshadowed |
| Texture memory per room | 250–400 MB |
| Hero textures | 2K; tiling surfaces 512–1K |

## 6.11 "PS2 authenticity" mode (optional)

If the goal is to reproduce the original rather than evoke it:

- Internal resolution 640×448, upscaled with bilinear or nearest.
- Textures capped at 256 px; no normal maps; vertex lighting.
- One dynamic shadow-casting light; everything else baked.
- 4:3 frame with black bars.
- Dither on gradients; FXAA only.
- Grain at 0.04–0.06, sized for 640×448, stepped at 30 fps.
- No bloom above 0.2; no chromatic aberration.
- 30 fps lock.

## 6.12 Anti-patterns (what will make it not read as SH3)

1. **Modern rust.** Edge-wear generators, cavity dirt and metalness maps produce *Battlefield* rust, not SH3 rust. SH3 rust is a painted, blotchy texture with a light-dependent specular, not a physically simulated corrosion.
2. **Saturated red everywhere.** See §5.1.
3. **Crisp 4K textures on PS2-shaped geometry.** The mismatch is the tell. Either raise the geometry or lower the texture.
4. **Uniform roughness.** The wet/dry law is the material signature.
5. **Fill light.** Any ambient that reveals the corners kills the composition.
6. **Symmetrical tiling.** SH3's walls are repetitive but broken by decals, damage and props at irregular intervals.
7. **Gore as decoration.** Every corpse, stain and organ should have a *cause* visible in the room.
8. **Jump-scare lighting.** SH3's light is steady and wrong, not strobing and loud.
9. **Clean UI and clean audio.** The radio static, the footsteps and the hum are part of the environment.
10. **Forgetting the ordinary world.** The horror only works if the mall, the office and the park are recognisably mundane first.

---

# PART VII — BUILD CHECKLISTS

## 7.1 Two-week "SH3 corridor" sprint

A single 30 m corridor, one room, one transition. This is the minimum viable slice that proves the look.

| Day | Task | Deliverable |
|---|---|---|
| 1 | Blockout at 1.9 m width, 2.7 m ceiling, 4 doorways, one window with blinds | Playable greybox |
| 1 | Set project to baked lighting, manual exposure, 30 fps lock | Settings committed |
| 2 | Author 4 tiling materials: painted plaster, glazed tile, rusted steel, concrete | Material instances |
| 2 | Build `M_MASTER_SH3` with Base / Grime / Organic / Emissive layers | Master material |
| 3 | Implement `CreepMask` + `Corruption` MPC; test 0→1 over 4 s | Working mask |
| 3 | Author the organic layer: veins, pores, wet normal, pulse | Flesh layer |
| 4 | Implement WPO breathing on wall meshes only | Moving walls |
| 4 | Author blood decals: old stain, fresh film, thin wash, drips | 6 decals |
| 5 | Lighting pass 1: fluorescent troffers, exit sign, one desk lamp | Lit corridor |
| 5 | Bake; fix seams; add blind shadows | Baked lightmap |
| 6 | Flashlight: spot light, light function, shake, shadow settings | Playable flashlight |
| 7 | Transition blueprint: 8 beats, timeline, audio, camera | Triggerable shift |
| 8 | Post stack: grain, bloom, grade, vignette, CA | Post material |
| 9 | Set dressing pass: props, signage, paper, mugs, cables | Dressed corridor |
| 10 | Second pass on materials: wet/dry masks, edge damage | Refined surfaces |
| 11 | Performance pass: decal count, shadow cost, texture sizes | 60 fps at 1080p |
| 12 | "PS2 mode" variant: 640×448, 256 textures, vertex lighting | Toggle |
| 13 | Capture 12 shots: before, during, after; day/night; flashlight on/off | Shot library |
| 14 | QA against §7.2; fix; lock | Signed-off slice |

## 7.2 The fifteen-question QA

1. Is the room lit by a visible fixture?
2. Is there exactly one dominant light source?
3. Can I point to the darkest and brightest 5% of the frame?
4. Does every surface read as either wet or dry, not in between?
5. Is the red under 25% of the frame?
6. Is the "normal" world recognisably mundane?
7. Does the corruption start at a specific object or wound?
8. Does the organic layer share the base's blur and contrast?
9. Do the walls move less than 8 cm?
10. Does the flashlight cast a shadow of the player's own body?
11. Is there a repeated graphic motif across at least three assets?
12. Does the transition hurt the player character visibly?
13. Does the room become *quieter* after the transition?
14. Would this frame still read at 640×448 with grain?
15. If I removed the blood, would the room still be disturbing?

If the answer to 15 is no, the composition is doing the work that the lighting should be doing.

## 7.3 Asset lists by location (minimum viable)

**Mall.** Escalator (hero), shopfront glass modules, department-store signage, mannequins (4 poses), strollers, food trays, a fountain, potted palms, payphones, security cameras, sale banners, a wheelchair, shopping bags, a mop bucket.

**Station / underpass.** Turnstiles, ticket machines, timetables, platform benches, railings, cable trays, a train car (hero), maintenance cart, cable spools, warning tape, scaffolding, floodlight on a tripod, rebar bundles, a cement mixer, puddles.

**Hilltop.** Reception desk, photocopier, water cooler, filing cabinets, ergonomic chairs, dance-studio mirrors and barre, fabric swatch boards, mannequins, a bathtub (hero), a gurney, a doll, a wheelchair, motivational posters, the mouth/ear/eye photographs, chain-link panels, steam pipes, floor grates.

**Brookhaven.** Hospital beds, gurneys, IV stands, stainless trays, enamel sinks, medicine cabinets, privacy curtains, plastic sheeting, a large mirror (hero), a sink (hero), wheelchairs, specimen jars, the Halo of the Sun graffiti.

**Lakeside.** Ticket booth, turnstiles, popcorn cart, plush mascots (Robbie, Kathy, Huey, Dawn), carousel (hero: platform, canopy, 8 horses), coaster track and cars, funhouse mirrors, a "Danny" mannequin, warning signage, string lights, a calliope, church pews, altar, stained glass, candles.

## 7.4 Team and pipeline notes

- **One environment artist per location**, one material artist for the master material and decal library, one lighting artist, one VFX/technical artist for the transition.
- **The transition is a technical-artist-owned feature**, not a level-scripting afterthought. In SH3 it had its own programmer credit; treat it the same way.
- **Lock the palette before modelling.** A 6-colour board and a wet/dry reference sheet prevent the drift into generic rust.
- **Build the "normal" version first, to shipping quality.** The Otherworld is a modification of a believable place; if the base is greybox, the corruption has nothing to corrupt.

---

# APPENDIX A — SOURCE REGISTER

| # | Source | Type | Supports | Confidence |
|---|---|---|---|---|
| 1 | Silent Hill 3 credits, silenthillmemories.net/sh3/credits_en.htm | Primary (transcribed credits) | Roles: Hatakeda (graphics engine, Another World Evil Effect), Fukushima (shadow), Ito (art director), Owaku (scenario), lighting team | High |
| 2 | Konami SH3 "Program Block" staff essay by Norihito Hatakeda (JP, archived) `web.archive.org/web/20060822004534/http://www.konami.jp/gs/game/sh3/program/txt01.html` | Primary | Hatakeda's own account: SH2 pursued light/shadow realism; SH3 engine substantially rebuilt to express "fear and madness" | High |
| 3 | *Book of Lost Memories*, "Making of Silent Hill 3", pp. 073–080 (English translation, silenthillmemories.net) | Primary (developer round-table) | Real-time shifts; moving walls; Alessa's burns as the effect's imagery; noise ramp; "mother of God"; 10-month schedule context | High |
| 4 | IGN E3 2002 interview with Owaku, Yamaoka, Nakazawa (12 June 2002), mirrored at silenthillmemories.net | Primary (press) | Two-layer blood-vessel texture; "world alive"; "swallowed up"; Jacob's Ladder and Stephen King as influences; more of the game in the alternate world | High |
| 5 | Silent Hill Wiki: Norihito Hatakeda | Secondary | Engine built alone; cast/self shadows; later Kojima Productions | Medium |
| 6 | Silent Hill Wiki: Masahiro Ito | Secondary | Bacon, Janssen, Abakanowicz as cited influences; roles | Medium |
| 7 | Silent Hill Wiki: Otherworld (SH3 section) | Secondary | Orange/ocher palette; uterine reading; mouth/ear/eye quote; Valtiel; shifts hurt Heather | Medium |
| 8 | Silent Hill Wiki: Brookhaven Hospital | Secondary | 3F storeroom mirror; tendrils via sink; blood; reflection freezes | Medium |
| 9 | Silent Hill Wiki: Lakeside Amusement Park | Secondary | Borley warning sign, Danny, spiked ceiling, red mist; skinned carousel horses; mascots | Medium |
| 10 | Silent Hill Wiki: Central Square Shopping Center | Secondary | Three floors, five department stores, store list | Medium |
| 11 | silenthillmemories.net walkthroughs (Hilltop Center, Nightmare Hilltop) | Secondary | Floor names: Monica's Dance Studio, ECHO Interiors & Floor Fashions, KMN Auto Parts; bathtub room on 2F | Medium |
| 12 | Digital Foundry, "What went wrong with Silent Hill HD" (Eurogamer) | Secondary (technical) | PS2 bandwidth vs resolution; grain/fog as cohesion; remaster losses | Medium |
| 13 | Intermittent Mechanism, "Let's Study Horror Games, ep. 2" (2018) | Secondary (analysis) | Grain missing in remakes; layered Gaussian blur + saturation + over-exposure in Otherworld Brookhaven | Medium |
| 14 | WSGF thread on SH3 PC `disp.ini` | Secondary (user) | Separate display vs rendering resolution; "Noise Effect" toggle | Low–Medium |
| 15 | GATA Magazine, "Architecture of Fear: The Making of Silent Hill 3" (2024) | Secondary (retrospective) | Bosch's *Garden of Earthly Delights*; Heather/Claudia fashion design; Bacon/Lynch framing | Low–Medium |
| 16 | TechRadar, "Silent Hill 3 art director praises fan..." (2024) | Secondary (press) | Bathtub corpse wired to shower heads; Ito's approval | Medium |
| 17 | Game Developers Wiki: Norihito Hatakeda | Secondary | Program Block interview details; documentary misidentification | Low–Medium |
| 18 | "Creating Silent Hill 3" fan documentary (YouTube) | Secondary (video) | Ito Q&A paraphrase on SH1 male / SH2 female / SH3 mixed Otherworlds | Low |
| 19 | ResetEra thread on SH3 graphics | Anecdotal | Claimed double-pass offset "bump" trick on floor tiles | Low |
| 20 | jlv-notes Tumblr, "Experiment with Silent Hill 3 like texture effects" | Anecdotal (technical experiment) | Blob/quad-based texture effect reconstruction; debug view in documentary | Low |
| 21 | thegamingmuse, "Silent Hill 3 Analysis / Hilltop Center Level" (YouTube) | Secondary (analysis) | Six-storey building, five explorable floors; "Green Ridge Mental Health Clinic"; painting titles | Low–Medium |
| 22 | Masahiro Ito, X/Twitter posts (2019–2024) | Attributed (primary author) | Blind-slat shadow credit to Hatakeda/Fukushima; Bacon triptych source for Flesh Lip/Mandarin mouths; procedural blood | Medium |

Retrieval note: sources 1–4 were read in full; 5–17 and 21 were read in relevant sections; 18–20 and 22 were only available as snippets/search descriptions and are used only for colour, not for load-bearing claims.

---

# APPENDIX B — SAMPLED FRAME DATA

Method: 640 px-wide captures; quantise to 8 colours (median cut); mean luminance = mean of (R+G+B)/3; mean saturation = mean of (max−min)/255. Not colour-managed.

| Frame | Lum | Sat | Palette (share %) |
|---|---|---|---|
| Borley interior | 47.5 | 0.059 | `#524D3A` 15 · `#3A3225` 14 · `#0A0806` 13 · `#160F0B` 12 · `#201A12` 12 · `#29261B` 12 · `#040202` 11 · `#AAA591` 10 |
| Bloody passage | 67.5 | 0.320 | `#BE5B46` 15 · `#040101` 14 · `#BA3425` 14 · `#420C0A` 13 · `#130A09` 12 | 
| Bloody tables | 42.0 | 0.111 | `#100905` 16 · `#010000` 15 · `#644E33` 14 · `#4A2C1B` 14 · `#A2926C` 11 |
| Brookhaven Otherworld | 63.1 | 0.260 | `#2A0D07` 17 · `#8B3A15` 14 · `#AE7233` 13 · `#040001` 13 · `#EBD192` 11 |
| Bloody bathtub | 18.6 | 0.040 | `#000000` 39 · `#0D0503` 14 · `#1B130B` 14 · `#392D1F` 8 · `#AF9B79` 6 |
| Mirror room | 32.2 | 0.152 | `#211009` 17 · `#472914` 16 · `#291A0E` 13 · `#381F0F` 13 · `#7F4E20` 9 |
| Otherworld food court | 38.8 | 0.229 | `#290E08` 14 · `#401C12` 14 · `#762817` 14 · `#1D0A07` 14 · `#A64028` 11 |
| Station concourse | 42.0 | 0.066 | `#484639` 19 · `#0F110A` 13 · `#323229` 13 · `#302217` 11 · `#5F5949` 8 |
| Otherworld office | 24.6 | 0.133 | `#000000` 24 · `#521E0B` 17 · `#1C0704` 13 · `#3E0B05` 13 · `#8D6733` 8 |
| Real-world mall | 48.7 | 0.057 | `#000000` 17 · `#687358` 15 · `#12140B` 14 · `#444C35` 12 · `#A0AB8D` 10 |
| Meat gurney | 20.1 | 0.114 | `#000000` 22 · `#140A08` 18 · `#480A07` 12 · `#623325` 11 · `#3A1812` 10 |
| Otherworld transition | 42.6 | 0.087 | `#0B0403` 14 · `#21130F` 13 · `#6E4F43` 13 · `#40231C` 12 · `#BA9C8C` 12 |
| Blind-shadow corridor | 33.7 | 0.172 | `#3F1B12` 16 · `#793222` 13 · `#31160E` 12 · `#521F12` 12 · `#5A2A21` 12 |
| Underpass | 15.1 | 0.058 | `#23100D` 17 · `#030101` 16 · `#180806` 14 · `#533227` 10 |

---

# APPENDIX C — GLOSSARY

- **480i** — interlaced 640×480 output; SH3's native mode, no progressive-scan option.
- **CLUT** — colour look-up table; paletted PS2 textures, cheap in memory.
- **Creep mask** — the noise-and-height-driven mask that grows the organic layer over a surface.
- **DBuffer decal** — a deferred decal that writes normal/roughness, not just colour.
- **eDRAM** — the 4 MB embedded memory in the PS2 Graphics Synthesizer.
- **Fixed-function** — a rendering pipeline with no programmable shaders; blending is configured, not coded.
- **fBm** — fractal Brownian motion; summed octaves of noise used for organic masks.
- **MPC** — Material Parameter Collection (UE); a global set of scalars/vectors shared by materials.
- **POM** — parallax occlusion mapping; fake depth on flat surfaces.
- **SSS** — subsurface scattering; light bleeding through flesh.
- **WPO** — World Position Offset (UE); vertex displacement in the material.
- **Wet/dry law** — SH3's rule that every surface is either glossy-wet or chalk-dry, never in between.

---

# APPENDIX D — OPEN QUESTIONS

1. **Exact texture resolutions and layer counts in the shipping build.** The 2002 demo had two layers; the final game may use more. Not documented.
2. **How "moving walls" were implemented.** Vertex animation, bone-driven meshes, or mesh swaps? The credit says the walls move; the method is unknown.
3. **The grain algorithm.** Per-frame hash, scrolling noise texture, or hardware dither? The PC toggle proves it is a filter; the implementation is not public.
4. **Whether the transition is one system or several per-room scripts.** The separate credit suggests a system; the variation between rooms suggests per-room tuning.
5. **The identity of the chapel painter** and the exact Caravaggio references. The documentary paraphrase is the only lead.
6. **Team size and budget confirmation.** "About 40" at E3 2002; final credits list more names. The ten-month figure is Ito's, reported second-hand.
7. **Whether the PC port's "Rendering Resolution" affects texture assets or only the framebuffer.** The option name suggests render target size; community reports suggest texture quality.
8. **Whether the "peeling wallpaper" look in any room uses a dedicated peel shader** or is purely texture animation. No public technical breakdown exists.

If any of these matter to a production, the correct move is to emulate the *behaviour* (a global corruption scalar, a creeping mask, moving walls, grain) rather than to chase the original implementation.

---

# APPENDIX E — CLOSING VERDICT

*Silent Hill 3* is the cleanest example in games of **art direction as a system**. The team did not build a set of scary rooms; they built a machine that converts an ordinary building into a body, and then they let the player watch it happen in real time.

Everything else follows:

- The **palette** is a low-key olive world with a red-orange infection.
- The **materials** obey a wet/dry law and a four-layer stack.
- The **lighting** is one practical, one flashlight, no fill.
- The **post** is grain, crush, bloom and a warm clip.
- The **transition** is the hero effect, and it is a system, not a cutscene.
- The **level design** is a chain of containers, each entered and each found to contain the wrong thing.

For a modern team, the deliverable is not a rust texture pack. It is:

1. one master material with a `Corruption` scalar,
2. one creep function,
3. one vertex-breathing function,
4. one flashlight rig,
5. one post stack,
6. and the discipline to keep the ordinary world ordinary until the exact moment it is not.

That is the stapler. Everything else is furniture.

— Milton Waddams, Storage B
