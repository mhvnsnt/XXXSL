# Arzu — model inventory (IN REPO — pack landed 2026-12-08)

Evidence level: candidate — no file-level inspection exists for her yet unless stated below. Fields without evidence are UNKNOWN, never filled from listing copy.

## 1. Identity
- **Name:** Arzu
- **Maker / source:** GordoElcorado · RenderHub ($0.00 verified live, Extended Use)
- **Licence:** $0 — Extended Use
- **Base family:** DAZ Genesis 8 Female character
- **State:** queued — RenderHub run (boss pick 2026-12-08; also the Eirie free-check's closest free find)

## 2. Comes with (evidence on file)
- **Body + anatomy:** D0 owed — G8F standard applies (complete nude base by construction; gens via the DAZ add-on at port). The heaviest free full character found: ~180–200 lb heavy-curvy class, one class below Eirie.
- **Rig / toolchain:** G8F skeleton via the standard DAZ→Blender port
- **Animations / poses shipped:** not checked — UNKNOWN.
- **Physics package shipped:** not checked — UNKNOWN.
- **Keys / hair / outfits / accessories / makeup / tattoos / textures:** not inventoried — no file inspection exists.

## 3. Doesn't have / blockers
- File check on landing; she is also the base body of the free BBW stack (with dankedoo's Obese Body Morph + SY dials).

## 4. Can be added (from what we hold)
- Standard pool once pulled + inspected: attire-system registration + team kit (`kits-logos/` covers all 13 teams), CMU batch 1 (114 clips) + batch 2 via the universal retarget system, donor features (additive, physique-locked, per `FEATURE_HARVEST_STANDARD.md` — best rig/dials/physics: Roku (gifdoozer); best expressions: Valentina 207 FACS), and the held physics packages slated for ALL league models (Jolt 5.5.0 at runtime; Wiggle Bones / EXea Jiggle / Jiggle Physics / JiggleKit at build — full list in `roku-gifdoozer.md` §4). Component library not yet landed in repo — PROVISIONAL.

## 5. Spectrum filing
- Lane: heavy curvy · olive/tan skin — `SPECTRUM_FILING.md` (picture-judged where a picture exists; otherwise VISUAL UNVERIFIED).

## 6. FILE INVENTORY — pack in hand, landed 2026-12-08
Evidence basis: full extraction + file-level inventory of the downloaded zip (`PACK_INVENTORY.json` in the acquisition folder). Pack = 85 files, 75.2 MB extracted.
- **State: IN REPO** — original zip in `binaries-pieces/arzu/` (pieces + manifest.json, SHA-256 verified on origin/main). Local working copy: `~/workspace/xxxsl-acquisition/arzu/`.
- **Morphs (3 .dsf):** `Arzu Body.dsf` + `Arzu Head.dsf` — full-delta morphs against the Genesis 8 Female base geometry (parent `Genesis8Female.dsf`, vertex_count 16556, deltas for all 16556 verts); eyebrow geometry .dsf with skin-binding.
- **Presets (18 .duf):** Body/Head Apply+Remove (preset_shape), wearable brow preset; materials: Skin, Eyebrows, Eyelashes, Eyes x3 options, Lips x4 options, Makeup x4 options (preset_material).
- **Textures (33):** full skin set — face/torso/arms/legs/mouth diffuse + bump + normal + specular (27 at 4096x4096), eyes x3 colours, lashes, lips/makeup face variants (2000/2048).
- **Clothing: NONE in pack. Hair: NONE in pack.** Her attires come from the league attire system + fitted team kits (see docs/FITTING_SYSTEM.md).
- **D0 verdict (file-level):** the pack carries no body mesh of its own — the bare body IS the G8F base figure with her morphs applied: complete nude base by construction, nothing fused, nothing worn to remove. **Bare base: PASS by construction.** Anatomy: filename + full .duf/.dsf content scan = ZERO genital/anatomy content in the pack; anatomy arrives via the standard DAZ G8F Anatomical Elements add-on at port time (same status as the Shinteo girls). Port/render owed: the G8F base figure geometry (Genesis 8 Starter Essentials) is not on this machine yet — named gap, see FREE_GETS_LANDING_REPORT.md.
