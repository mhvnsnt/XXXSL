# Lucia (hobossy) — model inventory

Evidence basis: intake inspection 2026-12-06 (`INTAKE_INSPECTION.md`, Tier **S−**, hash matched), attire data `league/data/attires/lucia_hobossy.json`. **Not** Lucia (Sk1p) — a different model with its own entry (`lucia-sk1p.md`).

## 1. Identity
- **Name:** Lucia (hobossy version)
- **Maker / source:** hobossy · SmutBase (`lucia-hobossy.rar` → `Lucia.blend`, 1,000,816,501 B; SHA-256 matched)
- **Licence:** not recorded in the intake evidence — UNKNOWN
- **Base family:** the shared hobossy DAZ base body + MHX rig — identical "Base female" body (17,801 v, 556 keys, same category profile) as Mandy and Vicki; her value is her head, hair and wardrobe.
- **State:** on this machine (intake extraction `ext-lucia-hobossy/`; intake set in repo) — team/slot not assigned in the records used here

## 2. Comes with (file evidence)
- **Body + anatomy:** the shared base body with the full genital dial set. **Bare default: YES (intake-verified)** — same body as Mandy.
- **Rig / toolchain:** MHX rig expanded to **765 bones** (hair rigs included).
- **Animations / poses shipped:** none recorded in the file.
- **Physics package shipped:** none recorded (the shared hobossy base's jiggle is key-baked).
- **Shape keys / morphs:** **921 total shape keys in file — the most of the hobossy three**; the body carries the shared 556 (see `mandy.md` §2 for the category profile).
- **FACS / expressions:** the shared hobossy set — DAZ FACS subset keys + full teeth-mesh viseme set + expression presets (see `mandy.md`).
- **Physics in file:** none recorded (no cloth/soft-body in the intake record; the shared base's jiggle is key-baked).
- **Hair:** **7 card-hair variants** (Ashley_Hair_01–07, up to 125,886 v incl. a "Thicker Test") + particle hair (6 systems).
- **Outfits / attires:** bracelet / tank / shoes / shorts each carrying 35 morph-follow keys; full wardrobe itemization beyond those pieces UNKNOWN in the intake record.
- **Accessories:** bracelet (morph-follow, above).
- **Makeup:** UNKNOWN beyond the shared base's lip morphs. **Tattoos:** none recorded.
- **Skins / textures:** 104/105 images packed — effectively complete.

## 3. Doesn't have
- No simulation physics recorded.
- No team assignment yet.

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/lucia_hobossy.json` — 1 attire set registered (originals + team reskins); kit set follows team assignment.
- **Animations:** CMU batches via the universal retarget system; UAL1 battle set.
- **Donor features (additive, physique-locked):** physics standard from Roku (gifdoozer) BoneDynamics; her shared base is the library's best viseme/preset donor.
- **Components:** SY 200 G8 in hand (DAZ-family dials) — repo component library not yet landed, PROVISIONAL.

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
  - **Her fit:** DAZ soft-body data (in-repo) + Blender-chain packages — her 7 card-hair variants are natural jiggle chains; Jolt at runtime.

## 5. Spectrum filing
- **Lane:** mid curvy · **Ethnicity presentation:** not determinable (clay render) — `SPECTRUM_FILING.md`. Bare default YES (intake).
