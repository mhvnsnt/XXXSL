# Yennefer — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/yennefer.json` (15 sets — the deepest attire library in the batch).

## 1. Identity
- **Name:** Yennefer of Vengerberg (The Witcher)
- **Maker / source:** coderestricted · SmutBase project 2874beed-2951-4cbf-af18-4c4c2e299191, "Yennefer of Vengerberg HD" v5 (`yennefer_v5.blend`, 402 images packed/linked + companion textures zip)
- **Licence:** **CC0** (per listing) — clean to ship
- **Base family:** Genesis 8.1-based HD body in an MHX Blender build
- **State:** in repo (`binaries-pieces/yennefer` + `binaries-pieces/yennefer-textures`) — signed, **Salem Witches slot 2** (boss confirmed 2026-12-08)

## 2. Comes with (file evidence)
- **Body + anatomy:** body mesh `Yennefer of Vengerberg 8.1_HD` (18,675 v) carries **383 shape keys including the complete genital system modeled in the body itself** (LabiaMajora/LabiaMinora full sets, Vagina Open/Gape set, Anus Open/Gape set, clitoral set, prolapse set) — no separate gens object needed. **D0 bare: PASS (file level).**
- **Rig / toolchain:** `Yennefer` MHX armature, 528 bones. Standing/Laying pose actions included.
- **Animations / poses shipped:** **pose actions ship in the file: Standing and Laying poses.**
- **Physics package shipped:** none recorded in the file.
- **Shape keys / morphs:** 383 total. FBM body-type dials on the body mesh: BodySize, BodyTone, BodybuilderSize/Details, FitnessSize/Details, Heavy, PearFigure, Thin, Emaciated, Voluptuous, Height — plus the genital system above.
- **FACS / expressions:** included within the 383-key set; itemized FACS count not recorded — UNKNOWN beyond presence.
- **Physics in file:** none recorded.
- **Hair:** 2 hairdos — loose Hair + Mega Updo hair system with its own rigs.
- **Outfits / attires (15 sets, all separate objects, per outfit collections):** Classic, DLC, Destiny, Elementa, Fire Mage, Luxury, Modesty, Mystique, Wild, Wolfsbane, Arenaria Lace, Lilac Lace, Nilf Lingerie, Bondage (harness/cuffs/collar with their own micro-rigs), Extras (leather halter/pants/shorts).
- **Accessories:** bondage-set harness/cuffs/collar (micro-rigged); set-specific pieces per collection.
- **Makeup:** UNKNOWN (not itemized in the inspection). **Tattoos:** none recorded.
- **Skins / textures:** 402 images packed/linked in the .blend + companion texture zip landed (`binaries-pieces/yennefer-textures`).

## 3. Doesn't have
- No shipped physics recorded.
- No itemized makeup/tattoo record in the inspection evidence.

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/yennefer.json` — 15 attire sets registered (originals + team reskins); Salem Witches kit set in `kits-logos/salem-witches/`.
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set; her own Standing/Laying poses ship in-file.
- **Donor features (additive, physique-locked):** physics standard from Roku (gifdoozer) BoneDynamics; expression donors Valentina (207 FACS) / Roku (205). Her own 383-key set (full genital system + FBM range, CC0) makes her a clean-licence donor candidate under the harvest standard.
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
  - **Her fit:** Blender-chain packages apply at her build (her Mega Updo hair system is a natural jiggle chain); Jolt at runtime.

## 5. Spectrum filing
- **Lane:** slim athletic · **Ethnicity presentation:** white/European — `SPECTRUM_FILING.md`, picture-judged. PASS (file), CC0.
