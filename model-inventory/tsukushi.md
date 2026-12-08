# Tsukushi — model inventory

Evidence basis: **file-level inspection 2026-12-08** (`D0_CHECKS.md`, "Tsukushi — Beach Queens slot 1", file-level entry) — the SmutBase file was downloaded to this machine and opened in Blender 5.3.1. Supersedes the 2026-12-07 listing/maker-level check; the one named step this sheet had open (§3) is now done.

## 1. Identity
- **Name:** Tsukushi (Gen 1)
- **Maker / source:** Mustard · listing https://www.mustard3d.eu/models/tsukushi/ (v1a, Status: Public); download via SmutBase project 73ff77d2-abcc-48a1-9ee5-f418a44ac19d, "free download, no login needed" per the maker's page
- **Licence:** not recorded — UNKNOWN
- **Base family:** Mustard Gen 1 Blender build (MustardUI)
- **State:** file **on this machine and in repo** — SmutBase download `tsukushi_v1a.blend` (722,289,412 B, sha256 ecd70b2b75decc8f4b953a6fb552480758ed2ff637821365eed8a90791f5d0b9; byte size identical to the boss-disk `Tsukushi_model.blend` the manifest recorded), at `~/workspace/xxxsl-acquisition/tsukushi/` and `binaries-pieces/tsukushi/` (35 pieces + manifest) — **signed, Beach Queens slot 1** (boss conditional YES 2026-12-07; **D0 PASS, file-confirmed 2026-12-08**)

## 2. Comes with (file evidence, inspection 2026-12-08)
- **Body + anatomy:** one `Tsukushi Body` mesh (17,479 v / 17,763 p) with material slots Face / Tongue / Teeth / Torso / Legs / Arms / Fingernails / Toenails / **Tsukushi Genitalia (1,450 polys)** / **Tsukushi Anus (350 polys)** — the standard DAZ G8F gens add-on geometry, 1,840 verts across both zones. **Anatomy CONFIRMED at mesh level, displacement-measured:** `PBMGensOpen02` moves 1,484 of the 1,840 gen-zone verts (max 2.85 cm, zone-localized); `PBMAnusOpen` max 4.76 cm. **D0 bare: PASS (file level).** Nothing fused — outfits are separate meshes (below). A leftover raw Diffeomorphic DAZ scene (`DazStuffs` collection) also ships in the file, render-hidden; not the league body.
- **Rig / toolchain:** `Tsukushi_rig`, **759 bones** (MustardUI/Rigify-class + widget set), including **dedicated genital bones**: `vag.main`, `vag.controller`, `vag.top`, `vag.bottom`, `vag.scale`, `gen.mid`, `anus.main`, `anus.controller`, `anus.top`, `anus.bottom`, `anus.center.r`, `anus.center.l`, `anus.scale` — the listing claim verified in the file. Hair has its own 136-bone armature.
- **Animations / poses shipped:** none recorded in the file (no actions surfaced at inspection).
- **Physics package shipped:** none recorded beyond the rig.
- **Shape keys / morphs:** **290 on the body, ~86 of them genital** — the full DAZ gens PBM set (`PBMGensOpen01–03` / `Close01–03` / `Size` / `Position` / `PullOut`, Labia Majora/Minora styles + eversion, Glans Clitoris set, Clitoral Hood set, Vagina/Vaginal Orifice styles, Anus Open/Eversion/Position/PullOut/Styles, G3F+G8F gens correctives), plus genital vertex groups weighted on the body (`vag.main` 1,323 verts, `anus.center.r` 1,532, `anus.center.l` 1,136, + controller/top/bottom sets). Outfit meshes carry their own transferred morph sets (26–113 keys each).
- **FACS / expressions:** face keys are part of the body's 290-key set; itemized FACS count not separated at inspection.
- **Hair:** `Tsukushi Hair` — separate mesh, own armature (136 bones), hair pin material variant.
- **Outfits / attires (all separate meshes, own collections):** **Bikini** (Bra, Bottom), **Lingerie A** (Outfit), **Lingerie B** (Bra, Panty), **Lingerie C** (Top, Bottom, Stockings), **Sport** (Bra, Shorts), **Sweatshirt** (Sweatshirt, Top, Bottom), **Top** (Top, Panty), **Nyao** (Bodysuit, Ears), **Be Ambitious** (Jacket, Panties, Stockings, Leg Accessory, Bag).
- **Accessories:** **Extras** collection — Glasses, Hat.
- **Makeup:** materials/mesh properties via MustardUI; itemized options not separated at inspection. **Tattoos:** none recorded.
- **Skins / textures:** **154 of 155 images packed** into the .blend (external paths are dead DAZ-machine paths; the packed data renders — the D0 render is fully textured). No separate textures file exists or is owed.

## 3. Doesn't have
- ~~A file-level inspection on this machine~~ — **DONE 2026-12-08** (the step named here): the file was pulled from SmutBase, the layer dump run, and the bare-body render taken (`d0-tsukushi.png`). Result matched the expected outcome exactly: complete nude body, outfits as separate objects — **PASS stands, now file-confirmed.**
- A D0 GLB export + Godot load check — not yet run (same export queue as Yennefer/Roku).
- No attire-system JSON in the game project's attire index as of this inventory (a staging attires.json exists from the signing lane) — project wiring owed.

## 4. Can be added (from what we hold)
- **Attire system:** registration owed (above). MustardUI supports outfit import, so league kits can be fitted as further layers; Beach Queens kit set in `kits-logos/beach-queens/`.
- **Animations:** CMU batches via the universal retarget system; UAL1 battle set.
- **Donor features (additive, physique-locked):** the standard donor pool (expressions Valentina/Roku; physics Roku BoneDynamics standard) once her file is inspected and her own sets are inventoried.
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
  - **Her fit:** Mustard-line standard would be assessed at her layer dump; Blender-chain packages + Jolt are the slated route.

## 5. Spectrum filing
- **Lane:** slim petite · short · **Ethnicity presentation:** East Asian — `SPECTRUM_FILING.md`, picture-judged (maker's hero render). PASS (file-confirmed 2026-12-08).
