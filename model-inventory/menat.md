# Menat — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/menat.json` (data-only entry, ND).

## 1. Identity
- **Name:** Menat (Street Fighter)
- **Maker / source:** hobossy · SmutBase project a92deda0-e54d-445c-9241-60f195e47b44, "Menat - Street Fighter" (`menatsf5.rar` → `Menatsf5.blend` + texture folder)
- **Licence:** ⚠️ **CC BY-NC-ND 4.0 — ND: SHIP-BLOCKED.** She wires and plays locally but cannot ship in a release without the maker's permission (same status as both Rokus and the Female Draenei).
- **Base family:** Genesis 8 Female (DAZ body in a Blender/MHX-style build). A second G8F body variant is also in the file.
- **State:** in repo (`binaries-pieces/menat`) — **Florida Fighters slot 5** per D0/attire records. ⚠️ `roster.json` lists her on Atlanta Alphas — records disagree; wiring lane to reconcile.

## 2. Comes with (file evidence)
- **Body + anatomy:** G8F body mesh (`CP_Menat Mesh`, 20,141 v) with Genitalia material slots and the **full DAZ genital morph set** (PBMGensOpen01–03, PBMGensClose01–03, PBMGensSize/Position/PullOut, PBMAnusStyle01–03, PBMAnusEversion/PullOut). A second body variant (`CP_Menat Mesh.001`, Genitalia-1/Anus-2 slots) is also in the file. **D0 bare: PASS (file level).**
- **Rig / toolchain:** `CP_Menat` MHX-style armature, 719 bones (+ hair rig 22, crown rig 22).
- **Animations / poses shipped:** none recorded in the file.
- **Physics package shipped:** none recorded in the file.
- **Shape keys / morphs:** ~200 FACS + JCM keys, plus the genital set above.
- **FACS / expressions:** ~200 FACS keys (counted with the JCM set in the inspection).
- **Physics in file:** none recorded.
- **Hair:** hair as separate piece with its own small rig.
- **Outfits / attires:** her full suit broken into separate pieces, all swappable over the bare body: Suit (full), Suit Top, Suit Bottom1, Belt, Collar, Crown 1, Crown 2, Glove, Legging, Arm Shawl, Cloth 01, Cloth 02.
- **Accessories:** two crowns, collar, belt — itemized above.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** texture folder landed with the file.

## 3. Doesn't have
- Ship rights — ND licence (above). No other content gaps recorded.
- No shipped physics recorded.

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/menat.json` — 2 attire sets registered, **data-only flagged** (ND); Florida Fighters kit set in `kits-logos/florida-fighters/`.
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set.
- **Donor features (additive, physique-locked):** physics standard from Roku (gifdoozer) BoneDynamics. ⚠️ Provenance rule: her own features carry ND — per `FEATURE_HARVEST_STANDARD.md`, a feature with a restrictive licence never silently spreads to other girls.
- **Components:** SY 200 G8 morph set in hand on this machine (G8F dials, pilot-proven additive on Katarin) — applicable to her G8F base; repo component library not yet landed — PROVISIONAL.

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
  - **Her fit:** DAZ soft-body data (Genesis 8, in-repo) + Blender-chain packages at port/build; Jolt at runtime. ND provenance rule applies to anything harvested FROM her.

## 5. Spectrum filing
- **Lane:** slim petite · **Ethnicity presentation:** Middle Eastern (Egyptian, tan skin) — `SPECTRUM_FILING.md`, picture-judged. PASS (file), ND ship-blocked.
