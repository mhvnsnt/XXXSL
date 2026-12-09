# Meena — model inventory (IN REPO — pack landed 2026-12-08)

Evidence level: candidate — no file-level inspection exists for her yet unless stated below. Fields without evidence are UNKNOWN, never filled from listing copy.

## 1. Identity
- **Name:** Meena
- **Maker / source:** zaap · RenderHub ($0.00)
- **Licence:** $0
- **Base family:** DAZ Genesis 8 Female character
- **State:** queued — RenderHub run (boss "Sure get her" 2026-12-08)

## 2. Comes with (evidence on file)
- **Body + anatomy:** D0 owed on landing — G8F standard applies.
- **Rig / toolchain:** G8F skeleton via the DAZ→Blender port
- **Animations / poses shipped:** not checked — UNKNOWN.
- **Physics package shipped:** not checked — UNKNOWN.
- **Keys / hair / outfits / accessories / makeup / tattoos / textures:** not inventoried — no file inspection exists.

## 3. Doesn't have / blockers
- Boss's visual read (2026-12-08): kind of basic, plain and simple, not sexy, whitewashed features ("Indian Barbie girl"). Still a get; filed with his read, not the listing's.

## 4. Can be added (from what we hold)
- Standard pool once pulled + inspected: attire-system registration + team kit (`kits-logos/` covers all 13 teams), CMU batch 1 (114 clips) + batch 2 via the universal retarget system, donor features (additive, physique-locked, per `FEATURE_HARVEST_STANDARD.md` — best rig/dials/physics: Roku (gifdoozer); best expressions: Valentina 207 FACS), and the held physics packages slated for ALL league models (Jolt 5.5.0 at runtime; Wiggle Bones / EXea Jiggle / Jiggle Physics / JiggleKit at build — full list in `roku-gifdoozer.md` §4). Component library not yet landed in repo — PROVISIONAL.

## 5. Spectrum filing
- Lane: VISUAL UNVERIFIED build (portrait only on file; the ~~tall heavy valkyrie 5'11"~~ label rested on listing measurements, struck) · South Asian presentation visible (bindi, nose ring, brown skin) — `SPECTRUM_FILING.md` (picture-judged where a picture exists; otherwise VISUAL UNVERIFIED).

## 6. FILE INVENTORY — pack in hand, landed 2026-12-08
Evidence basis: full extraction + file-level inventory of the downloaded zip (`PACK_INVENTORY.json` in the acquisition folder). Pack = 223 files, 122.0 MB extracted.
- **State: IN REPO** — original zip in `binaries-pieces/meena/` (pieces + manifest.json, SHA-256 verified on origin/main). Local working copy: `~/workspace/xxxsl-acquisition/meena/`.
- **Character preset:** `MeenaG8F.duf` (character) + Complete/Body/Head Apply+Remove presets.
- **Morphs (152 .dsf):** `ZZ Meena` (combined) + `ZZ Meena Body` + `ZZ Meena Head`; 4 JCMs (AbdomenUpper, ChestLower, ThighBend L/R); brow geometry; eyelash geometry with the full DAZ lash morph set (~20 bs_Eyelashes* dials) + the complete G8F FACS lash-follow set (facs_bs_* / facs_cbs_*); tear add-on geometry.
- **Materials:** Iray Uber skin MAT + Brows/Lashes/Tear MATs (preset_material).
- **Textures (18):** face/torso/arms/legs/mouth diffuse+bump+specular (14 at 4096x4096), eye, lashes, tear maps.
- **Clothing: NONE in pack. Hair: NONE in pack.** Her attires come from the league attire system + fitted team kits (see docs/FITTING_SYSTEM.md).
- **D0 verdict (file-level):** no body mesh in pack — the bare body IS the G8F base figure with her morphs applied: complete nude base by construction, nothing fused. **Bare base: PASS by construction.** Anatomy: filename + content scan = ZERO genital/anatomy content in pack; via the DAZ G8F Anatomical Elements add-on at port time (same as Shinteo girls). Port/render owed: G8F base figure geometry not on this machine yet — named gap, see FREE_GETS_LANDING_REPORT.md.
