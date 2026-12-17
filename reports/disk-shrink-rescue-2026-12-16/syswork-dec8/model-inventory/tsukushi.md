# Tsukushi — model inventory

Evidence basis: listing/maker-level check 2026-12-07 (`D0_CHECKS.md`) + repo manifest `models_source_library/manifests/tsukushi.json`. ⚠️ **Evidence level: her .blend is on the boss's disk, not on this machine** — the object-level inspection has not been run on her (named below). Everything marked "listing/maker evidence" is one grade below the file-level entries in this inventory.

## 1. Identity
- **Name:** Tsukushi (Gen 1)
- **Maker / source:** Mustard · listing https://www.mustard3d.eu/models/tsukushi/ (v1a, Status: Public); download via SmutBase project 73ff77d2-abcc-48a1-9ee5-f418a44ac19d, "free download, no login needed" per the maker's page
- **Licence:** not recorded — UNKNOWN
- **Base family:** Mustard Gen 1 Blender build (MustardUI)
- **State:** file on the boss's disk (`Tsukushi_model.blend`, 722,289,412 B, per repo manifest; textures complete per COMPLETENESS_AUDIT, no gaps recorded; readiness READY in the manifest) — **signed, Beach Queens slot 1** (boss conditional YES 2026-12-07; D0 PASS at listing/maker-standard level)

## 2. Comes with (listing/maker evidence)
- **Body + anatomy:** bare body base with **dedicated bones for the genitals** (her listing's own feature list) — genital bones exist to drive genital geometry on the bare body. Maker standard, documented in this project's own records: Mustard's builds carry modeled, openable genitals (MustardUI genital controls documented on his models' pages; his Gen 1 line's feature list includes the nude body). MustardUI itself supports outfit switching over a persistent body (mix parts from different outfits, automatic mask + armature-layer switching). **D0 verdict: PASS at listing/maker level; mesh-level confirmation still owed (§3).**
- **Rig / toolchain:** MustardUI rig (manifest: "Blender original — maker rig (MustardUI/Rigify-class), shape keys from source"); genital bones per the listing. Bone count UNKNOWN.
- **Animations / poses shipped:** UNKNOWN — her file has not been opened on this machine (see §1/§3).
- **Physics package shipped:** UNKNOWN — same reason.
- **Shape keys / morphs:** present per the manifest (maker rig, shape keys from source); inventory UNKNOWN until the file is opened here.
- **FACS / expressions:** UNKNOWN at this evidence level.
- **Physics in file:** UNKNOWN.
- **Hair:** "Original rigged hair" — its own separate piece (listing).
- **Outfits / attires:** "Original outfit" (the patterned bikini in the maker's hero render) + "Additional outfits (with different textures and customization options)", switchable via the **MustardUI outfit selector** ("Dedicated UI with outfit selector and materials/mesh properties").
- **Accessories:** UNKNOWN beyond the outfit sets.
- **Makeup:** materials/mesh properties via MustardUI; itemized options UNKNOWN. **Tattoos:** UNKNOWN.
- **Skins / textures:** complete per COMPLETENESS_AUDIT (manifest).

## 3. Doesn't have (at this evidence level)
- A file-level inspection on this machine — **the one named step that settles everything above:** open `Tsukushi_model.blend` (boss's disk copy, or a fresh pull inside the signed-in SmutBase run) and run the standard layer dump: hide all outfit collections via MustardUI, render the bare body front, list the object inventory. Expected result per the evidence: complete nude body, outfits as separate objects. If that dump showed fused clothing or no nude base, her PASS would flip to FAIL and the slot would reopen.
- No attire-system JSON in the attire index as of this inventory — wiring owed.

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
- **Lane:** slim petite · short · **Ethnicity presentation:** East Asian — `SPECTRUM_FILING.md`, picture-judged (maker's hero render). PASS (listing/maker level; mesh confirm owed).
