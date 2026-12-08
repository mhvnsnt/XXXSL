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
- **Rig / toolchain:** fully rigged (Source standard) — 230 bones on the ValveBiped skeleton incl. breast jiggle bones (Bip01_L/R_Breast0/1 + jiggle roots).
- **Animations / poses shipped:** UNKNOWN — Source-format animations were not inventoried at package level.
- **Physics package shipped:** breast jiggle bones ship in her skeleton (Bip01_L/R_Breast0/1 + jiggle roots — Source jigglebone class); no simulation data beyond that recorded.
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

- **Physics packages we hold (addendum 2026-12-08) — slated for ALL league models** per the standing work order in `ALL_MODELS_PHYSICS_RIGGING.md` ("special physics for all models"), fetched + verified in `LANE2_PHYSICS.md` and held at `~/workspace/xxxsl-work/refetch/physics/` unless noted in-repo:
  - **Jolt 5.5.0** (MIT) — the physics engine inside Godot 4.7: rigid bodies, ragdolls, contacts at runtime in the game.
  - **Wiggle Bones** (Hans_Xwh Wiggle 2 refactor, Blender 5.x, GPL-3.0) — springy rigid-body bones with mesh collision; bakes to keyframes for export.
  - **EXea Jiggle** (asnise, GPL-3.0) — spring dynamics on bone chains (hair/tails/clothes/breasts), per-layer stiffness/damping/gravity, clean bake.
  - **Jiggle Physics for Blender** (naelstrof, GPL-3.0) — Wiggle 2 fork, Verlet solver, live viewport jiggle.
  - **JiggleArmature** (cheece, MIT) — the original jiggle-bone tool (reference implementation).
  - **JiggleKit Free** (mendbox, GPL-3.0) — one-click jiggle bones + weights + colliders (free edition caps: 8 bones / 250-frame bake).
  - **Molecular+** (u3dreal, GPL-3.0) — particle solver: cloth-like sheets, springs, self-collision.
  - **MMD 9.32 + blender_mmd_tools** — Bullet physics for PMX models, imported into Blender with rigid bodies + joints.
  - **In-repo:** active-ragdoll addon + ragdoll demo, bounded_buoyancy (swimming), VRM spring_bone1 (hair/breast jiggle), DAZ soft-body data (Genesis 3/8/9, MHX, Rigify2), cloth_drape tool, ragdoll-kitten; plus the boss's own blend-physics-playground set (wiggle_2_ultimate, Gravity Collider bone-physics addon, auto jiggle setup script).
  - **In-library donor setup:** Roku (gifdoozer)'s shipped BoneDynamics configuration — the donor standard these packages are tuned against. Drive targets are the league skeleton's breast bones (`SPR_L/R_Breast`, `builds/league_skeleton/`).
  - **Her fit:** Post-conversion: Blender-chain packages at build; Jolt at runtime.

## 5. Spectrum filing
- **Lane:** tall slim · tall · **Ethnicity presentation:** fantasy dark-elf (two skin variants pictured) — `SPECTRUM_FILING.md`, picture-judged. PASS (package evidence), CC0, SFM format.
