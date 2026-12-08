# Roku (Cabot V2.0) — model inventory

Evidence basis: intake inspection 2026-12-06 (`INTAKE_INSPECTION.md`, Tier **B** partial). **Not** Roku (gifdoozer) — a different model (`roku-gifdoozer.md`).

## 1. Identity
- **Name:** Roku (Cabot V2.0 version)
- **Maker / source:** Cabot · SmutBase (`roku-cabot-v2.blend`, 145,954,540 B; SHA-256 matched; unpacked copy 223,669,487 B)
- **Licence:** ⚠️ **ND licence** (per the project record: both Roku models in the intake carry the ND licence) — **ship-blocked** without maker permission
- **Base family:** game-model port (custom skeletons per outfit)
- **State:** in repo (intake; `binaries-pieces/roku-cabot-v2`)

## 2. Comes with (file evidence)
- **Body:** complete game body mesh (SK_Roku_v3_LOD0, 75,980 v) and a bikini outfit (BIKINI1_LOD0, 59,185 v) ship in the file, so **bikini default works**. **Bare default: PARTIAL** — see §3.
- **Rig / toolchain:** game-model port — master "rig" 633 bones; body skeleton SK_Roku_v3_LOD0 (217 bones) plus a 186-bone LOD0 skeleton duplicated per outfit (bikini, bunny corset/ears/upper, sailor top/skirt, shibari, pants, tongue), braid armatures (44 ×2), hair skeletons (22 ×2). Face controllers present (65 face-ish bones per skeleton).
- **Animations / poses shipped:** none recorded in the file.
- **Physics package shipped:** 2 small CLOTH-modifier meshes (90 v each) ship; no soft-body.
- **Shape keys / morphs:** only **36 in file**. Body has 27: 11 expression keys (S_smile, S_pout, S_cheeksfull, S_ulipup, S_lipbite, S_gulp, S_lipsuck…) + CS_/CSD_ pose correctives. **No body dials.**
- **FACS / expressions:** the 11 S_ keys + face bones.
- **Physics in file:** 2 small CLOTH-modifier meshes (90 v each); no soft-body.
- **Hair:** braid + hair skeletons per outfit (above).
- **Outfits / attires:** large outfit library included — bunny (corset/ears/upper), sailor (top/skirt), shibari, bikini, pants sets, each with its own duplicated skeleton.
- **Accessories:** bunny ears (outfit set, above); further itemization UNKNOWN.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** 55/57 images packed.

## 3. Doesn't have
- **Zero genital/anatomy keys or geometry** — matching the maker's own page note. **Anatomy layer build required before she can pass the bare default** (intake open item #3); her bikini default already works.
- No body morph dials at all.
- Ship rights — ND licence (above).

## 4. Can be added (from what we hold)
- **Anatomy layer build (the named fix):** a gens/anatomy component build on her complete game body — repo component library not yet landed, PROVISIONAL. In-library anatomy donors: Yennefer (CC0 full genital system), Shadowheart (GP set), Roku (gifdoozer) (ND-flagged — provenance rule applies).
- **Attire system:** no cabot-specific attire JSON in the attire index (the `roku.json` entry is the gifdoozer girl's, data-only) — registration owed if she is wired.
- **Animations:** CMU batches via the universal retarget system; UAL1 battle set. Her per-outfit duplicated skeletons make retarget mapping heavier than the MHX girls — noted, not costed.
- **Donor features (additive, physique-locked):** expressions/dials from the library donors (Valentina 207 FACS / Roku gifdoozer 1,144 keys) as mapped deltas; physics standard from Roku (gifdoozer) BoneDynamics (her own cloth bits are second in the intake).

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
  - **Her fit:** Blender-chain packages apply at build (her per-outfit skeletons multiply the setup work); Jolt at runtime. Anatomy layer build (§3) is the prior fix.

## 5. Spectrum filing
- **Lane:** slim petite + monster-girl (horns) · **Ethnicity presentation:** pale (clay render) — `SPECTRUM_FILING.md`, picture-judged. Bare NO — zero genital keys/geometry; anatomy layer owed. ND, ship-blocked.
