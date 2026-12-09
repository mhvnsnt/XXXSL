# XXXSL Component System — Report

Boss's order (2026-12-08 10:30): get the components, figure out how they swap
onto models, hunt more components worth having, and wire them into the
customization / parts-selection / creation menus everywhere components belong.
ADD (10:37): free equivalents for paid BBW morph packs — dankedoo's free
Obese Body Morph named as a get; Caroline-vs-free-stack comparison below.
Eirie remains the ONLY sanctioned paid exception; everything else here is free.

**Commits (on origin/main, verified by ancestry):** `cfdc5d2` (SY 200
pack landed, binaries-pieces) · `8d9c039` (component library + data
feed + game loader). The shared clone carried a 35-commit multi-lane
backlog and origin moved repeatedly during the push window; both
component commits are confirmed on origin/main.

---

## PART 1 — ACQUIRE

### In hand
- **SY 200 Free Morphs — Genesis 8 (SickleYield)** — 400 DSF dial files
  (200 sliders: body PBMs + head/face PHMs), G8F/G8M. Licence: free,
  commercial + merchant-resource use allowed, no raw redistribution.
  Zip sha256 `716a52307b7d645bfb363e7377d6b5f9c165ebab12744f80ebf1950b813b8ab1`,
  landed at repo `binaries-pieces/sy200-g8-morphs/` (commit `cfdc5d2`),
  extracted working copy at `~/workspace/xxxsl-acquisition/components/sy200-g8/`.
  This is the backbone pack: bust/waist/hip/booty/belly/muscle/height-class
  body dials plus a full face shelf (lips, nose, eyes, ears) in one licence.

### Incoming (registered, not duplicated)
- **Bimbo Lips Morphs (XR71, RenderHub $0)** — in the RenderHub browser
  lane's pull list. Picture: `signings2/comp-bimbo-lips.jpg`.
- **Gymbo Female Bodybuilder Morph + Gymbo Fantasy FBB (RenderHub $0)** —
  same lane. Picture: `signings2/comp-gymbo-female-bodybuilder.jpg`.
- **SY Big Booty Genesis 9 (SickleYield, 3DShards $0.00)** — NOT
  plain-downloadable: 3DShards is a WooCommerce storefront, the file sits
  behind an account checkout. Queued-for-browser with the exact URL
  https://3dshards.com/product/sy-big-booty-genesis-9/ — 5 gender-neutral
  G9 butt morphs, merchant-resource per the maker's DA post. Promo picture
  saved + verified: `signings2/comp-sy-big-booty-g9.jpg`.

### The free BBW component (boss's named get)
- **dankedoo — Obese Body Morph for G8F** (DeviantArt, 2023-01-27, free).
  Registered as its own library entry `dankedoo-obese-g8f`. NOT
  plain-downloadable: the DeviantArt download endpoint answers **404
  without a session** (verified 2026-12-08 by direct request). Queued for
  the signed-in DeviantArt browser lane (fmmgmars) with the exact URL
  https://www.deviantart.com/dankedoo/art/Obese-Body-Morph-for-G8F-946908678
  — a one-click pull there. Around it, the whole dankedoo freebie family
  is registered as `dankedoo-stack` (Beach Ball Belly, Big Thigh, Bubble
  Butt for G8F; Gigantic Ass + Vore Belly for G9; Fantasy Ear + Imperfection
  Morphs for G9). Per the Eirie free check: the Obese dial is body-only,
  fetish-leaning, no face, no skin, no verifiable promo picture (none
  staged, per the picture rule).

### Hunted and registered (25 components total in the library)
Full per-component manifests (maker, source URL, licence, price, target
bases, what it changes, pull status) live in repo `components/<id>.json`.
Coverage by need:

- **Body morph systems:** SY 200 G8 (in hand), SY 200 G9 (catalogued,
  DeviantArt re-upload — original host dead), Gymbo Fitness Body (separate
  bust + booty dials), CGI Female Plus G9, Female Plus 2.0, Mia Sand Body
  Morphs, Amy AiMei (3DShards $0), kemel 3 Morphs G9.
- **Booty/belly/bust specialists:** SY Big Booty G9, dankedoo stack,
  N-RArts Pointed Breasts, MA G8F Torso Morphs 02 (MythosArcane).
- **Face:** Bimbo Lips (incoming), Renderosity face shelf (Zev0 Growing
  Up / Skin Builder class entries catalogued from FREE_NUDE_MORPHS.md),
  SY 200 PHM shelf (in hand).
- **Gens for the class-B girls** (Gerudo pack, Lilith, Master Raven class —
  bare body, no anatomy in file): **ITF Dev Kit G9** (free G9 Gens Female
  geograft — the gens component) + **ITF Dev Kit G8F** edition. Both
  queued-for-browser with source URLs in their manifests.
- **Jiggle/physics:** AC Freebie Breast Animation (free — the jiggle
  answer). Paid jiggle tooling is side-note only (below).
- **Skin/texture components:** Felldude freebies (Natural Breast Morphs +
  Skin Bump 8K), GD Skin Patches, Cayman Torso UVs utility, HevieState3D
  G9 detail maps (LICENCE CAUTION in manifest: the maker's paid SONSY
  EULA bans game use — free-slice terms must be verified at pull time).
- **Owned already:** "12 the Girls Morph Pack" (532 MB, boss's disk) —
  registered `owned_user_disk`, lands with the downloads copy run.

### Priced side-notes (NOT bought — comparison records only)
Caroline $8.00 (see comparison below) · Art Theory Face Morphs G9 $6.90 ·
rendorgal nipple add-ons $6.40/$9.60 · Muscle Mommy G9 $5.99 · Amy The
Doll $7.20 · Grimm's Body Morph 02 $3.00 · One Click Obese $3.00 · Oh She
Thicc $5.00 · G9 Starter Essentials Expansion $26.99 · Jiggle Wiggle
(RenderHub, paid DAZ script tool) · Golden Palace / New Gens (paid gens
sets — the free ITF Dev Kits cover the need first) · SONSY 2023 $14.97
(**game-use BAN in its EULA — never buy**).

### Caroline vs the free stack (honest)
**Caroline (bikdingle, RenderHub, $8.00)** is morphs ONLY: one sculpted,
cohesive BBW body + matching head morph set for G8F, ethnicity-neutral,
no skin. What the paid sculpt does that stacked free dials don't:
- One authored proportion set — body AND face arrive together, in balance,
  on a single dial set; the free stack has **no BBW head/face at all**.
- Sculpted transitions: her deformation is authored to hold together at
  full dial (joints, belly fold, neck), where stacked third-party dials
  at extreme values break at joints and belly (DAZ-forum consensus,
  confirmed by the Eirie free check's stack test).
- Zero fitting labour per girl: dial, done.

What the free stack does that Caroline doesn't:
- **$0**, and it is the registered route: dankedoo Obese + Beach Ball
  Belly + Big Thigh + Bubble Butt + SY 200 detail dials + Female Plus 2.0,
  all G8F dials that compose with everything else in this library.
- Modular per-part control (belly vs thigh vs butt dialed independently)
  and a **more extreme range** — dankedoo goes past Caroline's scale;
  Caroline is one fixed proportion set you cannot re-balance.
- No single point of failure: if one dial misbehaves on a girl, swap that
  one dial; Caroline is take-it-or-leave-it per girl.

Net: the free stack reaches obese *mass* with more range and more control;
it does not reach a sculpted character's coherence or give her a face.
Caroline stays a priced side-note. **Not bought. Eirie ($6, already
authorized in the RenderHub lane) remains the only paid exception.**

---

## PART 2 — SWAPPABLE METHOD + PILOT PROOF

### The pipeline (industry standard, non-destructive)
- **DAZ-native route (G8F/G9 girls at port time):** component DSFs load
  onto the base figure in the DAZ→Blender port (Diffeomorphic); dials
  stay live sliders in the ported file.
- **Blender route (.blend-native girls):** a DSF is gzip JSON; its
  `modifier_library[0].morph.deltas.values` are `[vertex_id, dx, dy, dz]`
  in cm against the base figure's vertex order. Each morph becomes ONE
  additive shape key `COMP_<Pack>_<Dial>` on the girl's body mesh, with
  the channel min/max as the slider range and an `xxxsl_components`
  JSON record embedded in the file.
- **HARD RULES kept:** components are ADDITIVE (basis + all existing keys
  untouched, proven by per-key sha256); PHYSIQUE LOCK (a component joins
  a girl's build only as a deliberate, recorded dial setting in
  `components.json` applications, with provenance + licence); unit scale
  is derived per mesh as `span/175.3` (DAZ cm reference), never assumed.

### The vertex-order gate (the pilot's real finding)
DSF deltas only land correctly if the girl's port preserved the DAZ base
vertex order. Measured on two G8F girls in hand:
- **Katarin (Eteeming port) — FAILS.** Every test morph (glutes, lips,
  breasts, ankles) scatters across all height bands (lip deltas land on
  feet verts). Her porter reordered the vertex buffer. Blind DSF
  application to her would corrupt the mesh. Her pilot file was deleted,
  not shipped.
- **Menat (hobossy port, Diffeomorphic-style, Z-up metres) — PASSES.**
  GlutesSize deltas concentrate at the hip (below).

Rule going forward, now written into `components/README.md`: **per-girl
vertex-order validation (this exact histogram diagnostic) gates every
DSF application.** Girls who fail get components at DAZ-port time or via
donor shape-key transfer instead — never by blind index application.

### Pilot — Menat × SY 200 GlutesSize (PASS)
Pilot file: `~/workspace/xxxsl-wiring/component-pilot/menat_components_pilot.blend`
(stats: `pilot_result_menat.json` in the same dir). Dial left at **0.0** —
no physique change shipped; this proves the mechanism.
- 765/765 DSF deltas applied as one additive key `COMP_SY200_GlutesSize`,
  slider range −0.5…1.0 from the DSF channel.
- **Preservation: 238/238 pre-existing shape keys byte-identical**
  (per-key sha256 of coordinate buffers, before vs after). Basis untouched.
- **Placement: 574/765 displaced verts (75%) land in the hip band**
  (height fraction 0.45–0.65) vs a 33% random baseline on the same mesh;
  displaced centroid at hip height 0.948 m, on the back side of the depth
  centre; mean delta points backward (+Y local = back under the
  Diffeomorphic frame).
- One honest defect, fixed and recorded: the first apply used a wrong
  scale branch (1.0402 instead of 0.010404 — a cm/m slip), producing a
  100× dial. The saved pilot file was corrected to the proper scale
  (max single-vert displacement 0.0376 m at full dial, mean 4.4 mm —
  plausible for this morph). Preservation/placement numbers are
  scale-independent and were measured on the same delta set.
- Renders are OWED: three render attempts were OOM-killed while other
  lanes saturated the machine, and the wrong-scale renders were deleted
  rather than shipped as evidence. The numeric proof above stands on its
  own; renders regenerate from the pilot file in one short session.

---

## PART 3 — WIRED INTO THE GAME

- **Library (repo `components/`, commit `8d9c039`):** 25 manifests
  (`<id>.json`: id, name, maker, category — lips/booty/bust/waist/muscle/
  height/face/gens/jiggle/skin/body — target bases, dial range, licence,
  price, source URL, status, file location, what it changes, picture)
  + `README.md` documenting the method and the vertex-order gate.
  Generator: `builds/siren_league_game/league/tools/gen_components.py`.
- **Menu data feed:** `league/data/components.json` (project + repo copy)
  lists every component with category, compatible bases and pull status,
  plus `applications` — the recorded per-girl dial settings (Menat pilot
  is application #1). Structured to be read directly by the
  parts-selection UI: filter by category + target base, join applications
  by girl slug.
- **Loader (minimal code change, tested):** `league/league_data.gd` gains
  `components` + `component_applications` vars and one quiet load block,
  same pattern as the existing morph data. Headless Godot 4.7.2 boot of
  the full project prints `… morph_packs=9 components=25` — loads clean,
  nothing else disturbed (the fighter3d preload errors in the local copy
  are pre-existing missing-import noise, unrelated).
- **Which screens consume it:** the **Locker** customization /
  parts-selection UI (per-girl component dials alongside her own keys in
  `morph_map.json` and the role presets in `morph_packs.json`) and the
  **character-creation flow** (component shelf for new builds). Attire
  interplay: components sit UNDER attires — a dialed body is the body the
  per-body fitting rule refits her pieces over, and her reskin/original
  piece library is unaffected. Deeper UI construction (the dial shelf
  widgets themselves) is a Locker-lane build; the data + loader + spec
  above are the complete contract it builds against — no half-code shipped.

## Ranked next steps
1. DeviantArt lane pulls dankedoo Obese + family (signed-in, one click
   each) → lands the free BBW component in hand.
2. RenderHub lane completes Bimbo Lips + Gymbo ×2 + SY Big Booty G9
   (3DShards account checkout) → 4 more components in hand.
3. Run the vertex-order diagnostic across all G8F/G9 girls in hand and
   publish the pass/fail table in `components/` — it decides which girls
   can take dials today vs at re-port.
4. Regenerate the Menat pilot renders when the machine is quiet; add a
   dial 0/0.5/1 contact sheet to this report's folder.
5. Locker lane builds the component dial shelf against `components.json`.
