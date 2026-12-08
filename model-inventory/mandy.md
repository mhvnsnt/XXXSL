# Mandy — model inventory

Evidence basis: intake inspection 2026-12-06 (`INTAKE_INSPECTION.md`, Tier **S−**, all hashes matched), attire data `league/data/attires/mandy.json`.

## 1. Identity
- **Name:** Mandy
- **Maker / source:** hobossy · SmutBase (`mandy.rar` → `mandy.blend`, 716,045,448 B; SHA-256 matched)
- **Licence:** not recorded in the intake evidence — UNKNOWN
- **Base family:** DAZ base body + MHX rig (Diffeomorphic). **Shared platform:** Mandy, Lucia (hobossy) and Vicki are three heads/wardrobes on **one identical DAZ base body (17,801 v) + MHX rig** — harvest the base once, apply three times; her per-girl value is her head morphs, hair and wardrobe.
- **State:** in repo (intake; `binaries-pieces/mandy`) — SIGNED, free agent (OPEN — boss pick) per roster record; no team in attire data yet

## 2. Comes with (file evidence)
- **Body + anatomy:** complete separate body mesh ("Base female", 17,801 v) with the full genital dial set. **Bare default: YES (intake-verified).** Bikini (`brabikini_`) and g-string are separate meshes; all outfits separate.
- **Rig / toolchain:** MHX "Female Rig", 387 bones, full MHX face-bone set (82 face-ish), dedicated breast bones (Pectoral + BreastUpper/Lower/Inner/Outer/Nipple per side). (A stray 36-bone head prop, PC_020_A_AGT_HEAD_003, also sits in the scene.)
- **Animations / poses shipped:** no actions in the file.
- **Physics package shipped:** no cloth/soft-body/rigid simulation ships; jiggle is key-baked (ButtJiggle_1–7 shape keys). Modifier stack: ARMATURE + CORRECTIVE_SMOOTH + SUBSURF + 14 DISPLACE.
- **Shape keys / morphs:** 722 in file; the body carries **556**: breasts 86 · genital/anatomy 76 · face morphs 65 · torso/belly 45 · mouth/lips 40 · thighs/legs 27 · glutes 14 · full-body BodyShape/FBM 13 · neck 7 · arms 4 · hips 3 · waist 0 (covered by the torso set) · 94 JCM pose correctives · **ButtJiggle_1–7** keys.
- **FACS / expressions:** DAZ FACS subset as keys (facs_bs_/facs_ctrl_: EyeBlink, JawOpen, eye-look set, MouthFunnel…) + **full viseme set on the teeth mesh** (facs_ctrl_vAA…vW) + expression presets (Face_Preset: Pleasure 04–07, Flirt 01–02, Tired) + HD LusciousLips morphs; face is also bone-driven.
- **Physics in file:** no cloth/soft-body/rigid modifiers. Jiggle is key-baked (ButtJiggle). Body stack: ARMATURE + CORRECTIVE_SMOOTH + SUBSURF + 14 DISPLACE.
- **Hair:** 4 particle systems on the separate head mesh (6,632 v).
- **Outfits / attires:** military fatigues (with 64 morph-follow keys), cropped tank, jean shorts, flip-flops, bikini, g-string — all separate meshes.
- **Accessories:** glasses, necklace, smart watch.
- **Makeup:** HD LusciousLips morphs recorded; broader makeup options UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** 93/94 images **packed** — effectively complete. No actions in file.

## 3. Doesn't have
- No simulation physics (jiggle is key-baked only).
- No team assignment yet.

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/mandy.json` — 2 attire sets registered (originals + team reskins); kit set follows her team assignment (`kits-logos/` covers all 13 teams).
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set.
- **Donor features (additive, physique-locked):** physics standard from Roku (gifdoozer) BoneDynamics; rig/dial donor standard is Roku (gifdoozer) (600 bones / 1,144 keys). Her shared hobossy base is itself the library's **best viseme + expression-preset donor** (teeth-mesh viseme set + named presets).
- **Components:** SY 200 G8 morph set in hand (her base is the DAZ/MHX family the G8 dials target at port) — repo component library not yet landed, PROVISIONAL.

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
  - **Her fit:** DAZ soft-body data (in-repo) + Blender-chain packages; Jolt at runtime.

## 5. Spectrum filing
- **Lane:** mid curvy · **Ethnicity presentation:** not determinable (clay render) — `SPECTRUM_FILING.md`, picture-judged. Bare default YES (intake).
