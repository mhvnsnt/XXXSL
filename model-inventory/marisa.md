# Marisa — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/marisa.json`.

## 1. Identity
- **Name:** Marisa (Street Fighter 6)
- **Maker / source:** Vana3D · SmutBase project 34a90aa7-5f2b-403f-84a7-760d547df4e7, "Marisa (SF6) v1.0" (`SF6_Marisa_v1.0.blend` + `textures_pE7zcYu.rar`)
- **Licence:** not recorded in the inspection evidence — UNKNOWN
- **Base family:** custom build (Blender). The package also contains an alternate `0.Body.Futa` body mesh — present in the package, **not** the league build; the Female body is the one documented here.
- **State:** in repo (`binaries-pieces/marisa` + `binaries-pieces/marisa-textures`) — **Florida Fighters slot 4** per D0/attire records. ⚠️ `roster.json` lists her on Atlanta Alphas — records disagree; wiring lane to reconcile.

## 2. Comes with (file evidence)
- **Body + anatomy:** `0.Body.Female` (23,399 v) complete, with `VaginaOpen` and `AnusOpen` shape keys (+ Costume1/Costume2 fit keys). Head/eyes/lashes/mouth are separate meshes. **D0 bare: PASS (file level).**
- **Rig / toolchain:** `Rig.Body`, 877 bones.
- **Animations / poses shipped:** none recorded in the file.
- **Physics package shipped:** none recorded in the file.
- **Shape keys / morphs:** anatomy keys + costume fit keys above; full count not recorded — UNKNOWN.
- **FACS / expressions:** no dedicated set recorded — UNKNOWN.
- **Physics in file:** none recorded.
- **Hair:** hair ships per-costume (1.Hair, 2.Hair as separate objects).
- **Outfits / attires (2 costumes, fully separate objects):**
  1. **Costume 1**: top, skirt, pants, gloves, footwear, hair
  2. **Costume 2**: jacket, shirt, trousers, scarf, belt, glasses, jewels, mocassini (loafers), hair
- **Accessories:** glasses, jewels, scarf, belt (Costume 2).
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** ✅ **complete as downloaded** (corrected 2026-12-08 — an earlier "partial / esf017 maps missing" note was a misread of the archive listing and does not reproduce). The texture rar (33 files, 1.3 GB uncompressed) carries the Marisa_1/FUTA UDIM PNG tiles **and** all 26 `esf017_*.tga` maps the .blend references (head/cloth/hair/eye albedo, masks, normals) plus the `cayley_interior_4k.hdr`. Verified by a Blender 5.3.1 headless dump of the .blend's image datablocks (every referenced file resolves on disk) and by listing the landed rar itself (sha256 d2cd3877…ea6). No re-pull owed.

## 3. Doesn't have
- No shipped physics recorded.
- No recorded expression set.

## 4. Can be added (from what we hold)
- **Attire system:** `league/data/attires/marisa.json` — 2 attire sets registered (originals + team reskins); Florida Fighters kit set in `kits-logos/florida-fighters/`.
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set.
- **Donor features (additive, physique-locked):** expressions from Valentina (207 FACS) / Roku (gifdoozer) (205); physics standard from Roku (gifdoozer) BoneDynamics.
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
  - **Her fit:** Blender-chain packages apply at her build; Jolt at runtime.

## 5. Spectrum filing
- **Lane:** VISUAL UNVERIFIED for build (her own-file render would not render in the filing audit — `SPECTRUM_FILING.md` §2). Bare status PASS (file) carried from D0 evidence; texture set verified complete 2026-12-08 (see §2).
