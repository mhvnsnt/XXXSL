# Mileena — model inventory

Evidence basis: repo manifest only (`models_source_library/manifests/mileena.json` + `binaries-pieces/mileena-source/manifest.json`). ⚠️ **Evidence level: manifest-level — no D0 file inspection of her exists in the records used here.** Fields the manifest doesn't carry are UNKNOWN.

## 1. Identity
- **Name:** Mileena (Mortal Kombat X)
- **Maker / source:** Mavixtious · SmutBase (`Mileena-MKX_model.rar` + `Mileena-MKX_textures.7z`, 41 entries, 204,214,477 B uncompressed)
- **Licence:** not recorded in the manifest — UNKNOWN
- **Base family:** Blender original — maker rig (MustardUI/Rigify-class), shape keys from source (per manifest)
- **State:** in repo (`binaries-pieces/mileena-source`, 9 pieces) — roster record: The HellHounds, IN FLIGHT; game export `mileena.glb` exists per the manifest (export-side manifest at `builds/siren_league_game/models/manifests/mileena.json`)

## 2. Comes with (manifest evidence)
- **Body + anatomy:** UNKNOWN — no bare/anatomy inspection recorded.
- **Rig / toolchain:** maker rig, MustardUI/Rigify-class (manifest). Bone count UNKNOWN.
- **Animations / poses shipped:** UNKNOWN — no file-level inspection recorded (manifest-level entry).
- **Physics package shipped:** UNKNOWN — same reason.
- **Shape keys / morphs:** "shape keys from source" (manifest); counts/sets UNKNOWN.
- **FACS / expressions:** UNKNOWN.
- **Physics in file:** UNKNOWN.
- **Hair:** UNKNOWN.
- **Outfits / attires:** UNKNOWN (model archive carries 1 entry per the manifest; no itemization recorded).
- **Accessories / makeup / tattoos:** UNKNOWN.
- **Skins / textures:** **complete** (manifest).

## 3. Doesn't have (recorded gaps)
- Manifest records **no gaps**: `source_missing: []`, `not_yet_filed: []`, readiness **READY**.
- The gap this inventory records instead: **no D0 bare/anatomy verification exists for her** — she has never been through the file-level layer dump the signed girls have. That check is owed before any bare-default claim.

## 4. Can be added (from what we hold)
- **Animations:** CMU batches via the universal retarget system; UAL1 battle set; her GLB export already exists for the game side.
- **Attire system:** no mileena attire JSON in the attire index as of this inventory — registration owed; HellHounds kit set in `kits-logos/hellhounds/`.
- **Donor features / components:** the standard pool applies after her D0 inspection establishes what she actually has (PROVISIONAL until then).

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
  - **Her fit:** Assessed at her owed D0 inspection; Blender-chain packages + Jolt are the slated route.

## 5. Spectrum filing
- **Lane:** VISUAL UNVERIFIED — no picture on file (`SPECTRUM_FILING.md` §3, manifest-only name). Bare/anatomy: not checked.
