# Helen Parr / Elastigirl — model inventory

Evidence basis: **two distinct builds of the same character, both file-inspected 2026-12-08** (`D0_CHECKS.md`): (A) the JawSFM SFM set + GMod port (package/MDL-level inspection), and (B) **gorodork's "Elastigirl Definitive" Blender original** (full Blender file inspection, Blender 5.3.1). D0 renders: `d0-helen-parr.png` (SFM set) and `d0-elastigirl-definitive.png` (gorodork build) in `~/workspace/xxxsl-review/signings2/`.

## 1. Identity
- **Name:** Helen Parr / Elastigirl (The Incredibles)
- **Build A — SFM set:** SFMLab. Two sets were downloaded (see §2A):
  - The thumbnail-matched listing **"Helen Parr [Gmod]" by SFMLab-Import** — the only current Helen listing whose thumbnail shows the full-body extreme-hourglass cartoon build in the boss's picture. ⚠️ The hunt's item number **96828 does not resolve on the live SFMLab site** (legacy pre-migration number); the listing was identified by thumbnail match, not by number.
  - The **SFM original "Helen Parr (Incredibles)" by JawSFM** (current item 3299), downloaded before the pin arrived.
- **Build B — Elastigirl Definitive:** **gorodork**, SmutBase project 2af2a877-5d9c-4ef6-baf8-e47b59ea3c73 (published 2023-06-22) — the maker's second "Definitive" build after Mei. `SKD_HELEN_DEFINITIVE_V1.rar` (91,654,567 B, SHA-256 `3f73a07b…f1aed9e6a9` — exact match with the listing checksum), extracted at `~/workspace/xxxsl-acquisition/elastigirl-definitive/`.
- **Licence:** Build A: **CC0 1.0** on both listings — clean to ship. Build B: ⚠️ **CC BY-NC-ND 4.0 — ND FLAG**: wires and plays locally, **ship-blocked pending maker permission** (same status as Menat and the Rokus).
- **Base family:** Build A: Source Filmmaker model (SFM original) + a GMod port of the same model (credits on the port: model by Skuddbutt, SFM port by JawSFM, GMod port by zikielelel). Build B: custom Blender build (Rigify).
- **State:** Build A: on this machine, D0-inspected (PASS, see §2A), conversion to Blender/Godot still owed. Build B: **in repo** (`binaries-pieces/elastigirl-definitive` + manifest), D0-inspected (PASS, see §2B), **MEI-class qualifier #12** (`docs/TOP_STANDARDS.md`).

## 2B. Comes with — Build B, Elastigirl Definitive by gorodork (file evidence, Blender 5.3.1)
- **Body + anatomy:** **PASS, complete (file level).** One `Body` mesh (17,234 v / 17,186 polys) with material slots Head / Torso / Legs / Arms / **Genitalia** — the Genitalia slot carries **1,840 polys of modeled genital geometry**. Two anatomy shape keys, displacement-verified: `Vagina_Gape` (1,185 verts, pelvis-localized), `Anus_Gape` (1,525 verts). Hiding all six outfit collections leaves the full nude body (D0 render-proven). No separate pubic-hair mesh; keys are **not** propagated to teeth/tongue sub-meshes.
- **Rig / toolchain:** Rigify `Rig`, **924 bones** (full face-rig widget set: brow/lid/jaw/tongue controllers), + source metarig (174 bones) + hair micro-rigs (ChinaHair armature 20 bones, Ponytail armature 2 bones). Eyes / Eyelashes / Eyebrows / Teeth Top+Bottom / Tongue are separate meshes.
- **Outfits — 6 complete sets, every piece a separate mesh in its own collection:** Red Suit (8 pieces), China Dress (5), Comfy (3), Shadbase Gym (3, top carries pink/white bra material variants), Micro Bikini (2), Swimsuit (1). **Accessories:** 3 glasses styles (cateye, aviator, smart). **Hair:** 3 styles — Default, Chinese (own 20-bone rig + bun), Ponytail (own 2-bone rig).
- **Animations / poses shipped:** **none** (0 actions). **Physics shipped:** **none** (no rigid bodies / particles / sim data).
- **Textures:** 58 images, 57 packed into the .blend.
- **MEI-class scoring (summary; full entry in `docs/TOP_STANDARDS.md` #12):** meets the bare-body/anatomy trait outright; **exceeds the reference** on rig (924 vs Mei's 710 bones) and wardrobe (6 sets + 3 hairs + 3 glasses vs 5 sets); matches on single-file hash-verified integrity; **below the reference** on anatomy-key depth (2 unpropagated gape keys vs 7 propagated) — **QUALIFIES**.

## 2. Comes with — Build A, SFM set (download record + package inspection)
- **SFM original set — all 7 version files saved:** Helen_Parr_Elastigirl_V1.0 / v1.1 / v1.2 / v1.3 / v1.4 / v1.5 / v1.5b .rar (10.3–23.9 MB each, SHA-256 recorded in the download report). The listing's external MEGA "Subdivided/Smoothed Body" extra was **not** downloaded (off-site link, not a file on the listing page).
- **GMod port set:** `helen.rar` (10.3 MB saved) — contents per the page's file listing: materials under `JawSFM/Incredibles/HelenParr/` (helenBody, helenClothes, Helen_Elastigirl_Logo_dif, …) and `models/JawSFM/Incredibles/Helen_Parr_BodyRelis2.mdl`.
- **Body + anatomy:** **D0-OWED** — bare/anatomy not yet checked at file level. The hunt recorded: SFM format (the Caldreth SFM→Blender conversion path applies); the pictured build is the extreme-hourglass/BBL archetype in cartoon form.
- **Rig / keys / physics / hair / outfits / makeup / tattoos:** UNKNOWN until the SFM set is converted and inspected. The "shaved" texture prototype mentioned in the port's description is not a file on the page (a 2023 comment says it was hosted on filedropper and could not be retrieved).

- **Rig / toolchain:** see §2 body text.
- **Animations / poses shipped:** UNKNOWN — downloaded, not yet converted or inspected.
- **Physics package shipped:** UNKNOWN — same reason (Source-format jigglebones, if any, surface at conversion).

## 3. Doesn't have (as downloaded)
- Build A: a Blender/Godot conversion — she is raw SFM/GMod packages (inspection done; conversion is the remaining step).
- Build A: the off-site MEGA "Subdivided/Smoothed Body" extra (not pulled).
- Build B: shipped animations and shipped physics (none in file); a pubic-hair mesh; physique dials (one fixed build, same as the Mei reference).
- Build B: ship rights — ND licence (above).

## 4. Can be added (from what we hold)
- **Conversion pipeline (Build A):** the proven SFM route (Crowbar → SMD → Blender), same as Caldreth's named path.
- **Attire system / kits / animations:** Build B's six sets are her original piece library (originals kept + reskins rule); registration for both builds follows the attire lane; the standard pool (CMU/UAL retarget, donor features) applies — Build B's 924-bone Rigify rig is the retarget-friendly one.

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
  - **Her fit:** Post-conversion: Blender-chain packages at build; Jolt at runtime.

## 5. Spectrum filing
- **Lane:** extreme hourglass · **Ethnicity presentation:** white/European (stylized) — `SPECTRUM_FILING.md`, picture-judged from the listing thumbnail. **Both builds now D0 PASS (file-confirmed)** — proven bare with anatomy. Build A free (SFMLab), CC0; Build B free (SmutBase), CC BY-NC-ND (ship-blocked).
