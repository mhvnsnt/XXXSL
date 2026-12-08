# Mei — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/mei.json`. Facts without inspection evidence are marked UNKNOWN.

## 1. Identity
- **Name:** Mei
- **Maker / source:** gorodork · SmutBase project c46e5ac2-fe7f-4e9b-bdd8-e97cd1729743 (`MEI_DEFINITIVE.rar` → `Mei_definitive.blend`)
- **Licence:** not recorded in the inspection evidence — UNKNOWN (no ND flag recorded)
- **Base family:** Genesis 8 Female body in a Rigify Blender build
- **State:** in repo (`binaries-pieces/mei`) — signed, **Cairo Sphinxes slot 1** (boss confirmed 2026-12-08)

## 2. Comes with (file evidence)
- **Body + anatomy:** complete G8F body, one `Body` mesh (15,167 v) with Face / Torso / Legs / Arms / **Genitals** material slots; genital geometry present; separate `Pubic_Hair` mesh. **D0 bare: PASS (file level).** Nothing fused.
- **Rig / toolchain:** Rigify `Mei_Rig`, 710 bones (+ source metarig 159, Pajamei hair rig 29, handbag rig 3). No baked actions in file.
- **Animations / poses shipped:** none baked in the file (animations come from retargeting, as standard).
- **Physics package shipped:** none recorded in the file.
- **Shape keys / morphs:** 7 + Basis on the body, all anatomy/cleavage keys: `Cleavage`, `Pussy_Open`, `Anus_Open`, `Glutes1_Spread`, `Glutes2_Spread`, `Genesis8Female__SL_Sphincter_Inflate`, `…_Inflate_Out` (mirrored onto nails / pubic hair / teeth / tongue).
- **FACS / expressions:** no dedicated face/expression key set recorded — UNKNOWN beyond the anatomy keys above.
- **Physics in file:** none recorded.
- **Hair:** base Hair mesh; `Pajamei_Hair` variant (own hair rig) in the Pajamas set.
- **Outfits / attires (5 complete sets, all separate objects):**
  1. **Default** (Overwatch parka look): outfit, pants, boots, gloves, belts, neckfur, arms, backpack, glasses, hairpin
  2. **Gym**: top, shorts, socks, gloves (+ weight-bar prop)
  3. **Micro Bikini**: top, bottom, aviator glasses, bracelet, flip-flops, nails
  4. **Pajamas**: shirt, shorts, own hair variant
  5. **Sexy Dress**: dress, panty, shoes, handbag, pearl earrings, pearl necklace, bracelet, glasses, nails
- **Accessories:** glasses (×2 styles), backpack, handbag, pearl jewelry, bracelet — itemized above.
- **Makeup:** UNKNOWN (not recorded). **Tattoos:** none recorded. **Nails:** separate nail meshes in two sets.
- **Skins / textures:** texture set landed with the file (repo `binaries-pieces/mei`); completeness beyond that UNKNOWN.

## 3. Doesn't have
- **No physique morph dials and no alternate body-type meshes** — one body, fixed proportions; the "5 body types" on her costume sheet are the 5 outfits.
- No recorded expression/FACS key set.
- No shipped physics (no cloth/soft-body recorded).

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/mei.json` — 5 attire sets registered (originals + team reskins per the 2026-12-08 reskin rule); Cairo Sphinxes kit set in `kits-logos/cairo-sphinxes/` (home + away, 7 pieces per colourway).
- **Animations:** CMU batch 1 (114 clips, on main) + batch 2 (landing incrementally, see `CMU_BATCH2_REPORT.md`) via the universal retarget system (`ANIMATION_UNIVERSAL_RETARGET_SYSTEM.md`); UAL1 set is the battle-proven clip family (pilot: Lucia Sk1p).
- **Donor features (additive, physique-locked, per `FEATURE_HARVEST_STANDARD.md`):** expression set from Valentina (207 FACS keys, best-in-library) or Roku (gifdoozer) (205); viseme set from the hobossy base; physics standard from Roku (gifdoozer) — BoneDynamics settings, the library's only shipped physics.
- **Components:** component library not yet landed in repo (`components/` + `components.json` pending) — PROVISIONAL. In hand on this machine: SY 200 G8 morph set (G8F dials; pilot-proven additive on Katarin) at `~/workspace/xxxsl-acquisition/components/sy200-g8/`.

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
  - **Her fit:** Blender-chain packages (Wiggle Bones / EXea Jiggle / JiggleKit) apply at her build; Jolt drives her at runtime.

## 5. Spectrum filing
- **Lane:** mid curvy · **Ethnicity presentation:** East Asian (from `SPECTRUM_FILING.md`, picture-judged)
