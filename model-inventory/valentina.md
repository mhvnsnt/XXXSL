# Valentina — model inventory

Evidence basis: intake inspection 2026-12-06 (`INTAKE_INSPECTION.md`, Tier **S**), attire data `league/data/attires/valentina.json`.

## 1. Identity
- **Name:** Valentina
- **Maker / source:** Aviamorra · SmutBase (`valentina.blend`, 102,237,992 B; SHA-256 matched; zstd-transport original kept untouched, unpacked copy 356,217,889 B)
- **Licence:** not recorded in the intake evidence — UNKNOWN
- **Base family:** **Genesis 9** + MHX rig
- **State:** in repo (intake; `binaries-pieces/valentina`) — SIGNED, free agent (OPEN — boss pick) per roster record

## 2. Comes with (file evidence)
- **Body + anatomy:** complete G9 body ("Genesis 9 Mesh", 35,086 v) with the GP anatomy dial set (38 genital/anatomy keys: GP_ Anus_Open/Bump/Contraction…, HipGenitalBulge). **Bare default: YES (intake-verified).** Dress, shoes, watches, ring, piercing are separate outfit meshes.
- **Rig / toolchain:** MHX "Valentina" armature, **579 bones**, plus the most complete GZM face-gizmo set in the intake (dedicated blink, brow, cheek-puff, mouth-corner, tongue, nostril gizmos).
- **Animations / poses shipped:** none recorded in the file.
- **Physics package shipped:** none shipped (modifier stack: ARMATURE + SUBSURF only).
- **Shape keys / morphs:** 816 in file; body carries **635**: **FACS/expressions 207** · mouth/lips 91 · breasts 67 · thighs/legs 66 · eyes/lids 46 · face morphs 45 · genital/anatomy 38 · shoulders 21 · torso 20 · neck 17 · arms 16 · glutes 12 · hips 7 · waist 3. Lashes and tear meshes carry 57 keys each; fiber eyebrows 54 keys; separate G9 mouth and eyes meshes.
- **FACS / expressions:** **207 FACS keys — the best dedicated expression key set in the intake** (tied at the top with Roku (gifdoozer)'s 205), on top of the bone/gizmo face rig.
- **Physics in file:** none shipped (ARMATURE + SUBSURF only).
- **Hair:** groom hair as curves; fiber eyebrows (51,308 v).
- **Outfits / attires:** dress, shoes as separate meshes (itemized in §2 body line).
- **Accessories:** watches, ring, piercing.
- **Makeup:** UNKNOWN (not itemized at intake). **Tattoos:** none recorded.
- **Skins / textures:** ⚠️ **textures MISSING-PENDING** — 0/58 images packed, all external paths; her separate texture download was not in the intake batch. Per FULL_PACKAGE_RULE this is a pending item, not a model defect. Everything else (hair groom, outfit set, lashes/tears/mouth) is in the file.

## 3. Doesn't have
- Her texture set in hand (pending separate download — intake open item #1).
- No shipped physics.

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/valentina.json` — 2 attire sets registered (originals + team reskins); kit set follows team assignment.
- **Animations:** CMU batches via the universal retarget system; UAL1 battle set.
- **Donor value:** she is the library's **best-expression donor** (207 FACS keys on a clean G9 base with gizmo controls) per the intake donor nominations.
- **Donor features (additive, physique-locked):** physics standard from Roku (gifdoozer) BoneDynamics; rig runner-up is her own 579-bone MHX G9.
- **Components:** G9-targeted components are the thin spot in the library — SY Big Booty G9 (SickleYield, free, 3DShards) is queued in the component build; repo component library not yet landed, PROVISIONAL.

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
  - **Her fit:** DAZ soft-body data (Genesis 9, in-repo) + Blender-chain packages; Jolt at runtime.

## 5. Spectrum filing
- **Lane:** slim athletic · **Ethnicity presentation:** tan skin — `SPECTRUM_FILING.md`, picture-judged. Bare default YES (intake); textures pending.
