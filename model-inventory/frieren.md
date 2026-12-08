# Frieren — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/frieren.json`.

## 1. Identity
- **Name:** Frieren (Beyond Journey's End)
- **Maker / source:** CatDreamer · SmutBase project d6dbdd92-f39e-4ddf-a0bc-ee48971a32f8 (`Frieren_xmXanim.rar` → `Frieren rig.blend` + TGA texture set)
- **Licence:** not recorded in the inspection evidence — UNKNOWN
- **Base family:** custom anime build (Blender / Rigify)
- **State:** in repo (`binaries-pieces/frieren`) — team **Sleepy Hollow Mythics** per attire data (boss team pick was still open at signing-wiring time; attire lane filed Mythics)

## 2. Comes with (file evidence)
- **Body + anatomy:** single `Frieren body` mesh (29,964 v) with anatomy modeled in the body mesh: shape-key group `--GENITALS--` (`vag open`, `anus open`) + `wgts genitals` rig widget. **D0 bare: PASS (file level).**
- **Rig:** Rigify `Frieren rig`, 712 bones. No baked actions.
- **Shape keys / morphs:** genital set above; full face set below. Total key count not recorded — UNKNOWN.
- **FACS / expressions:** unusually complete for an anime build — visemes (Ah/I/U/Oh), Smile / Sad / Angry / Happy / Kiss / Grin / Neko faces, brow and eyelid key sets, eyes-closed set.
- **Physics in file:** none recorded.
- **Hair:** 5 separate hair meshes.
- **Outfits / attires:** one outfit, all separate objects in the `Cloth Frieren` collection: Dress, Shirt, Top shirt, Pants, boots, earrings. Props separate: Wand, Suit case.
- **Accessories:** earrings; wand + suitcase props.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** TGA texture set landed with the file.

## 3. Doesn't have
- Only one source outfit (attire depth comes from the attire system, §4).
- No shipped physics recorded.
- No physique/body-type dial set recorded.

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/frieren.json` — 2 attire sets registered (originals + team reskins); Mythics kit set in `kits-logos/sleepy-hollow-mythics/`.
- **Animations:** CMU batches via the universal retarget system (batch 1 complete, 114 clips; batch 2 landing — `CMU_BATCH2_REPORT.md`); UAL1 battle set.
- **Donor features (additive, physique-locked):** physics standard from Roku (gifdoozer) BoneDynamics; body-dial donor standard is Roku (gifdoozer) (1,144 keys) — transfer as mapped deltas only, per `FEATURE_HARVEST_STANDARD.md`.
- **Components:** component library not yet landed in repo — PROVISIONAL (see `mei.md` §4 for the in-hand SY 200 set; note SY 200 is G8F-targeted and does not directly apply to her custom base).

## 5. Spectrum filing
- **Lane:** VISUAL UNVERIFIED for build (picture on file is a face close-up — `SPECTRUM_FILING.md` §2); elf presentation. Bare status PASS (file) carried from D0 evidence.
