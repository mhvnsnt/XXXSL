# Anemi — model inventory (IN REPO — pack landed 2026-12-09)

Evidence level: file-verified — full extraction + file-level inventory of the downloaded zip (`PACK_INVENTORY.json` in the acquisition folder), morph .dsf delta counts parsed 2026-12-09.

## 1. Identity
- **Name:** Anemi
- **Maker / source:** GordoElcorado · RenderHub ($0.00 free download, 2026-12-09)
- **Licence:** RenderHub Extended Use License ($0.00)
- **Base family:** DAZ Genesis 8 Female character
- **State:** IN REPO — original zip in `binaries-pieces/binaries-pieces/anemi/` (5 pieces + manifest.json, SHA-256 verified on origin/main). Local working copy: `~/workspace/xxxsl-acquisition/anemi/`.

## 2. Comes with (evidence on file)
- **Morphs (4 .dsf):** `Anemi Body` + `Anemi Head` — both full-delta (16,556 deltas vs the Genesis8Female base, 16,556 verts); eyebrow geometry (+ UV set).
- **Presets (20 .duf):** Body/Head Apply+Remove; material presets: Skin, Eyebrows, Eyelashes, Eyes x4, Lips x5, Makeup x4.
- **Textures (35):** face/torso/arms/legs diffuse+bump+specular (4096x4096), eyes x4 + eye bump, lips x5 + lip mask + lips bump/specular, makeup x3, teeth + teeth bump, nails shadow, micro detail maps.
- **Promo images:** 9 maker promo PNGs in the pack root (`Anemi 1.png` .. `Anemi 8.png`, `Anemi 1000.png`).
- **Rig / toolchain:** G8F skeleton via the DAZ→Blender port.
- **Animations / poses shipped:** none in pack.
- **Physics package shipped:** none in pack.
- **Clothing: NONE in pack. Hair: NONE in pack.** Her attires come from the league attire system + fitted team kits (see docs/FITTING_SYSTEM.md).

## 3. Doesn't have / blockers
- No body mesh in pack — she is morphs + skin on the G8F base figure (standard for this maker; same construction as Arzu).
- Anatomy: filename + content scan = ZERO genital/anatomy content in pack; via the DAZ G8F Anatomical Elements add-on at port time (same as Arzu).

## 4. Can be added (from what we hold)
- Standard pool once built: attire-system registration + team kit (`kits-logos/` covers all 13 teams), CMU batch 1 (114 clips) + batch 2 via the universal retarget system, donor features (additive, physique-locked, per `FEATURE_HARVEST_STANDARD.md`), and the held physics packages slated for ALL league models.

## 5. Spectrum filing
- Lane: VISUAL UNVERIFIED from records alone — 9 maker promo PNGs are in the pack for the visual filing pass; no filing verdict recorded from them yet.

## 6. FILE INVENTORY — pack in hand, landed 2026-12-09
Evidence basis: full extraction + file-level inventory of the downloaded zip (`PACK_INVENTORY.json` in the acquisition folder). Pack = 90 files, 94.7 MB extracted (94,709,957 B). Zip: 83,917,459 B, sha256 `91376776b7c383da99b5856bafe12196b5fb4742730201309d54a8a40b905e7e`.
- **D0 verdict (file-level):** no body mesh in pack — the bare body IS the G8F base figure with her morphs applied: complete nude base by construction, nothing fused. **Bare base: PASS by construction.** Anatomy: ZERO genital/anatomy content in pack; via the DAZ G8F Anatomical Elements add-on at port time. Port/render owed: G8F base figure geometry (Genesis 8 Starter Essentials) — the DAZ nine-file pull owns that fetch; D0 render fires the moment the base lands.
