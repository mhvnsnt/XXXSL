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
- **Rig / toolchain:** Rigify `Frieren rig`, 712 bones. No baked actions.
- **Animations / poses shipped:** none baked in the file.
- **Physics package shipped:** none recorded in the file.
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
  - **Her fit:** Blender-chain packages apply at her build (her 5 hair meshes are natural jiggle chains); Jolt at runtime.

## 5. Spectrum filing
- **Lane:** VISUAL UNVERIFIED for build (picture on file is a face close-up — `SPECTRUM_FILING.md` §2); elf presentation. Bare status PASS (file) carried from D0 evidence.
