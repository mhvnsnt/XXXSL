# Midna (imp form) — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/midna.json`.

## 1. Identity
- **Name:** Midna — **imp form only** (the package contains no Twili true-form model; that form is still owed)
- **Maker / source:** Uncle_Lu91, "The Midnight Princess 2.3" · SmutBase project e4bff253-4a43-43b9-9f4b-67da186bec1c (`Midna2.3.rar` → `Midna-2.3.blend` + full texture tree)
- **Licence:** not recorded in the inspection evidence — UNKNOWN
- **Base family:** custom build (Blender, dual rig)
- **State:** in repo (`binaries-pieces/midna`) — signed, **Sleepy Hollow Mythics slot 5** (boss, 2026-12-08)

## 2. Comes with (file evidence)
- **Body + anatomy:** `Midna-body` (16,560 v), complete body with modeled anatomy: keys `GenitalsAdjust`, `VagOpeness`, `No nipple shape`, `ButtRound`, `Big Belly`, plus a full genital control widget set (CS-Vag1/Vag2/VagHole/VagMaster, CS-Anus). **D0 bare: PASS (file level).** Nothing fused.
- **Rig / toolchain:** fully rigged, dual — `Midna.rig` 1,208 bones + Rigify `rig` 532 bones. **Baked actions included:** Midna_Float-Idle, Midna_Float-Idle-Relaxed, Midna-Alt, Midna-Keying.
- **Animations / poses shipped:** **4 baked actions ship in the file: Midna_Float-Idle, Midna_Float-Idle-Relaxed, Midna-Alt, Midna-Keying.**
- **Physics package shipped:** physics cage meshes ship in the file — `Breasts_Cage`, `Butt_Cage`, BodyPhysics / ClothPhysics collections (cages, not a solver setup).
- **Shape keys / morphs:** anatomy set above + body keys (ButtRound, Big Belly). Full count not recorded — UNKNOWN.
- **FACS / expressions:** no dedicated expression set recorded — UNKNOWN.
- **Physics in file:** physics cage meshes present — `Breasts_Cage`, `Butt_Cage`, BodyPhysics / ClothPhysics collections.
- **Hair:** 4 hair variants as separate meshes; Crown separate.
- **Outfits / attires:** clothing as separate objects in the `Clothing` collection: Midna-Shirt, Midna-Panties, Midna-TubeTop.
- **Accessories:** Crown.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded (her canon body markings are part of the skin/texture tree — not separately recorded).
- **Skins / textures:** full texture tree landed with the file.

## 3. Doesn't have
- **No Twili true-form model** in the package — owed as a separate acquisition.
- No recorded expression/FACS set.
- Only 3 source clothing pieces (attire depth from the attire system, §4).

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/midna.json` — 1 attire set registered (originals + team reskins); Mythics kit set in `kits-logos/sleepy-hollow-mythics/`.
- **Animations:** her own 4 baked actions ship in-file; CMU batches via the universal retarget system (batch 1 complete; batch 2 landing).
- **Donor features (additive, physique-locked):** expression donors Valentina (207 FACS) / Roku (gifdoozer) (205); her in-file physics cages pair with the Roku BoneDynamics donor standard for settings.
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
  - **Her fit:** Her cages pair with the Blender-chain packages at build; Jolt at runtime.

## 5. Spectrum filing
- **Lane:** shortstack + monster-girl · short · fantasy (imp) — `SPECTRUM_FILING.md`, picture-judged. PASS imp form only; Twili form owed.
