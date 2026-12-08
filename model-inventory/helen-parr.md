# Helen Parr / Elastigirl — model inventory

Evidence basis: download record 2026-12-08 (browser task report) + `HEAVY_HUNT.md`. ⚠️ **Evidence level: downloaded, NOT yet processed** — no file inspection has been run; everything below the identity/download facts is UNKNOWN or listing-level.

## 1. Identity
- **Name:** Helen Parr / Elastigirl (The Incredibles)
- **Maker / source:** SFMLab. Two sets were downloaded (see §2):
  - The thumbnail-matched listing **"Helen Parr [Gmod]" by SFMLab-Import** — the only current Helen listing whose thumbnail shows the full-body extreme-hourglass cartoon build in the boss's picture. ⚠️ The hunt's item number **96828 does not resolve on the live SFMLab site** (legacy pre-migration number); the listing was identified by thumbnail match, not by number.
  - The **SFM original "Helen Parr (Incredibles)" by JawSFM** (current item 3299), downloaded before the pin arrived.
- **Licence:** **CC0 1.0** on both listings — clean to ship
- **Base family:** Source Filmmaker model (SFM original) + a GMod port of the same model (credits on the port: model by Skuddbutt, SFM port by JawSFM, GMod port by zikielelel)
- **State:** **on this machine, unprocessed** — `~/workspace/browser_downloads/sess-3001141979/` (boss ordered 2026-12-08: "Get her and everything she comes with"; she is #22 on the in-game D0 render lane list, behind download → SFM conversion → D0 inspection → import)

## 2. Comes with (download record)
- **SFM original set — all 7 version files saved:** Helen_Parr_Elastigirl_V1.0 / v1.1 / v1.2 / v1.3 / v1.4 / v1.5 / v1.5b .rar (10.3–23.9 MB each, SHA-256 recorded in the download report). The listing's external MEGA "Subdivided/Smoothed Body" extra was **not** downloaded (off-site link, not a file on the listing page).
- **GMod port set:** `helen.rar` (10.3 MB saved) — contents per the page's file listing: materials under `JawSFM/Incredibles/HelenParr/` (helenBody, helenClothes, Helen_Elastigirl_Logo_dif, …) and `models/JawSFM/Incredibles/Helen_Parr_BodyRelis2.mdl`.
- **Body + anatomy:** **D0-OWED** — bare/anatomy not yet checked at file level. The hunt recorded: SFM format (the Caldreth SFM→Blender conversion path applies); the pictured build is the extreme-hourglass/BBL archetype in cartoon form.
- **Rig / keys / physics / hair / outfits / makeup / tattoos:** UNKNOWN until the SFM set is converted and inspected. The "shaved" texture prototype mentioned in the port's description is not a file on the page (a 2023 comment says it was hosted on filedropper and could not be retrieved).

- **Rig / toolchain:** see §2 body text.
- **Animations / poses shipped:** UNKNOWN — downloaded, not yet converted or inspected.
- **Physics package shipped:** UNKNOWN — same reason (Source-format jigglebones, if any, surface at conversion).

## 3. Doesn't have (as downloaded)
- A conversion or an inspection — she is raw SFM/GMod packages.
- The off-site MEGA "Subdivided/Smoothed Body" extra (not pulled).

## 4. Can be added (from what we hold)
- **Conversion pipeline:** the proven SFM route (Crowbar → SMD → Blender), same as Caldreth's named path.
- **Attire system / kits / animations:** registration follows conversion + D0 inspection; the standard pool (CMU/UAL retarget, donor features) applies after her own sets are inventoried — PROVISIONAL until then.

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
- **Lane:** extreme hourglass · **Ethnicity presentation:** white/European (stylized) — `SPECTRUM_FILING.md`, picture-judged from the listing thumbnail. Bare D0 owed (SFM format). Free (SFMLab), CC0.
