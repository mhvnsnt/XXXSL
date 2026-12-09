# Nanami — model inventory (IN REPO — pack landed 2026-12-08)

Evidence level: candidate — no file-level inspection exists for her yet unless stated below. Fields without evidence are UNKNOWN, never filled from listing copy.

## 1. Identity
- **Name:** Nanami
- **Maker / source:** Voyage · RenderHub ($0.00, Extended Use)
- **Licence:** $0 — Extended Use
- **Base family:** DAZ Genesis 8 Female full character (head/body morphs + own skin)
- **State:** queued — RenderHub run (boss pick 2026-12-08)

## 2. Comes with (evidence on file)
- **Body + anatomy:** Full character with own skin (free-check evidence); D0 on landing — G8F standard applies.
- **Rig / toolchain:** G8F skeleton via the DAZ→Blender port
- **Animations / poses shipped:** not checked — UNKNOWN.
- **Physics package shipped:** not checked — UNKNOWN.
- **Keys / hair / outfits / accessories / makeup / tattoos / textures:** not inventoried — no file inspection exists.

## 3. Doesn't have / blockers
- Boss-reclassified 2026-12-08: she is NOT a Christabella/Olla equivalent (she matched on listing words, not her picture). She stays in the pool as a slim-petite girl.

## 4. Can be added (from what we hold)
- Standard pool once pulled + inspected: attire-system registration + team kit (`kits-logos/` covers all 13 teams), CMU batch 1 (114 clips) + batch 2 via the universal retarget system, donor features (additive, physique-locked, per `FEATURE_HARVEST_STANDARD.md` — best rig/dials/physics: Roku (gifdoozer); best expressions: Valentina 207 FACS), and the held physics packages slated for ALL league models (Jolt 5.5.0 at runtime; Wiggle Bones / EXea Jiggle / Jiggle Physics / JiggleKit at build — full list in `roku-gifdoozer.md` §4). Component library not yet landed in repo — PROVISIONAL.

## 5. Spectrum filing
- Lane: slim petite (boss visual read, correction #1) · East Asian — `SPECTRUM_FILING.md` (picture-judged where a picture exists; otherwise VISUAL UNVERIFIED).

## 6. FILE INVENTORY — pack in hand, landed 2026-12-08
Evidence basis: full extraction + file-level inventory of the downloaded zip (`PACK_INVENTORY.json` in the acquisition folder). Pack = 86 files, 94.5 MB extracted.
- **State: IN REPO** — original zip in `binaries-pieces/nanami/` (pieces + manifest.json, SHA-256 verified on origin/main). Local working copy: `~/workspace/xxxsl-acquisition/nanami/`.
- **Morphs (3 .dsf):** `Nanami Body.dsf` + `Nanami Head.dsf` against the Genesis 8 Female base geometry (16556 verts); eyebrow geometry .dsf with skin-binding.
- **Presets (17 .duf):** Body/Head Apply+Remove, wearable brow preset; materials: Skin, Eyebrows, Eyelashes, Lips x5 options, Makeup x5 options.
- **Textures (31):** full skin set — face/torso/arms/legs/mouth with diffuse/bump/normal/specular (25 at 4096x4096), eyes/lashes/lips/makeup variants (2048).
- **Clothing: NONE in pack. Hair: NONE in pack.** Her attires come from the league attire system + fitted team kits (see docs/FITTING_SYSTEM.md).
- **D0 verdict (file-level):** no body mesh in pack — the bare body IS the G8F base figure with her morphs applied: complete nude base by construction, nothing fused. **Bare base: PASS by construction.** Anatomy: filename + content scan = ZERO genital/anatomy content in pack; via the DAZ G8F Anatomical Elements add-on at port time (same as Shinteo girls). Port/render owed: G8F base figure geometry not on this machine yet — named gap, see FREE_GETS_LANDING_REPORT.md.
