# Caldreth — model inventory

Evidence basis: package-level inspection 2026-12-08 (`D0_CHECKS.md`) — she is **SFM format**; inspection was by package inventory + MDL/VVD header parse + string audit (Blender cannot open MDL natively). Attire data `league/data/attires/caldreth.json` (data-only until conversion).

## 1. Identity
- **Name:** Caldreth (Fallen Throne)
- **Maker / source:** LordAardvark · SFMLab, "Caldreth 2018 [Fallen Throne]" (`Caldreth_DazV4_v1-0-0.7z` → `caldreth_dazv4.mdl` + `.vvd`, 100,299 verts; hair MDL; 33 VTF textures / 34 VMT materials)
- **Licence:** **CC0** — clean to ship
- **Base family:** Source Filmmaker model on the ValveBiped skeleton (DAZ V4-derived body)
- **State:** in repo (`binaries-pieces/caldreth`) — Mythics adoption batch (attire data: Sleepy Hollow Mythics)

## 2. Comes with (package evidence)
- **Body + anatomy:** the MDL's reference mesh is literally named `ref_caldreth_nude_dazv4.smd` — the nude body is the base. Modeled genitals are textured and flex-driven: full texture sets `genitals_exterior` + `genitals_interior` (light and dark skin variants), genital flex controllers (`anus_open`, `legs_forward_genitals`, `legs_out_genitals`, …). **D0 bare: PASS on anatomy/layers evidence.**
- **Rig:** fully rigged (Source standard) — 230 bones on the ValveBiped skeleton incl. breast jiggle bones (Bip01_L/R_Breast0/1 + jiggle roots).
- **Shape keys / morphs:** Source flex controllers instead of Blender shape keys — genital flex set above; full flex inventory beyond that UNKNOWN (package-level inspection).
- **FACS / expressions:** Source flex system; itemized set UNKNOWN.
- **Physics in file:** breast jiggle bones in the skeleton (Source jigglebone class); no simulation data beyond that recorded.
- **Hair:** separate hair MDL.
- **Outfits / attires:** the outfit is its own material set over the body materials — outfit_top / outfit_skirt / outfit_panties / outfit_boots / outfit_arms vs body materials (elf_face/torso/arms/legs).
- **Accessories:** UNKNOWN beyond the outfit material sets.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** **two full skin variants (pale + dark)** as the listing picture showed; 33 VTF textures / 34 VMT materials.

## 3. Doesn't have
- **Nothing Blender/Godot-ready out of the box** — she is SFM-native. League use needs the standard conversion (Crowbar decompile → SMD → Blender/Godot import). That is a pipeline step, not a model defect.
- No Blender-native shape-key/FACS record (flex data converts with the model; itemization owed post-conversion).

## 4. Can be added (from what we hold)
- **Conversion pipeline:** Crowbar/SMD → Blender is the league's proven SFM route (same path the Helen Parr SFM set will take).
- **Attire system:** `league/data/attires/caldreth.json` — 1 attire set registered, **data-only flagged** until conversion; Mythics kit set in `kits-logos/sleepy-hollow-mythics/`.
- **Animations:** CMU batches via the universal retarget system after conversion (batch 1 complete; batch 2 landing); UAL1 battle set.
- **Donor features (additive, physique-locked):** post-conversion, the standard donor pool applies (expressions Valentina/Roku; physics Roku BoneDynamics standard).
- **Components:** component library not yet landed in repo — PROVISIONAL.

## 5. Spectrum filing
- **Lane:** tall slim · tall · **Ethnicity presentation:** fantasy dark-elf (two skin variants pictured) — `SPECTRUM_FILING.md`, picture-judged. PASS (package evidence), CC0, SFM format.
