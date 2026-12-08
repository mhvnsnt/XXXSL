# Shadowheart — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`, priority check). ⚠️ Version note: the free SmutBase file is **Alpha 5**; the maker's latest (Gen 4 **Alpha 7**) is Patreon-gated. The companion "Textures - Alpha 2 and 3" file (453.85 MB) **was downloaded 2026-12-08 (later session)** and applied — see §2/§3 updates below.

## 1. Identity
- **Name:** Shadowheart (Baldur's Gate 3)
- **Maker / source:** Mustard · SmutBase project 93fd304a-56bb-486e-b050-8575bf7ce6bc, "[Baldur's Gate 3] Shadowheart", file entry "Model - Alpha 5" (`Shadowheart_model.blend`, SHA-256 verified against the listing's own published hash; size matches the repo manifest's boss-disk copy byte for byte)
- **Licence:** not recorded in the inspection evidence — UNKNOWN (no ND flag recorded)
- **Base family:** Genesis 9-based body, Mustard Blender build (MHX/GZM widget rig)
- **State:** in repo (`binaries-pieces/shadowheart`, commit `4cc7e7b`; textures companion in `binaries-pieces/shadowheart-textures`, landed 2026-12-08) — **Salem Witches slot 1, SIGNED**; repo count moved 19 → 20 of 289 at her landing

## 2. Comes with (file evidence)
- **Body + anatomy:** one `Shadowheart Body` mesh (42,062 v) with material slots Fingernails / Legs / Mouth Cavity / Arms / Head / Body / **Shadowheart Genitals** — a complete body with a dedicated genital material zone. **Anatomy CONFIRMED, modeled in the body mesh** (key set below). **D0 bare: PASS (file level).** Nothing fused.
- **Rig / toolchain:** `Shadowheart` armature, 516 bones (MHX/GZM widget rig set + a full face-controller hierarchy of 80+ control objects); physics collection with body collision cage.
- **Animations / poses shipped:** none recorded in the file.
- **Physics package shipped:** a physics collection with a body collision cage ships in the file, with her 747-key set mirrored onto the cage.
- **Shape keys / morphs:** **747 shape keys, 66 of them genital**: the full GP set — `GP_Vagina_Open1`–`Open5` (each with Squeeze / Stretch / Lower / FW variants), `GPV_Vagina_Open_LabiaFrontWiden_L/R`, `GP_VaginaProlapse_CervixOpening1–4`, `GP_Anus_Open1–3`, `GP_UrethraOpen2–4` + the `GP_UrethralOpening_*` set (Widen / Bump / Close / Deep / Puffy), `body_bs_HipGenitalBulge`. The same key set is mirrored on the physics collision cage.
- **FACS / expressions:** face-controller hierarchy (80+ control objects) in-file; itemized FACS key count UNKNOWN beyond the 747 total.
- **Physics in file:** physics collection with body collision cage (key set mirrored onto it).
- **Hair:** hair in its own collection.
- **Outfits / attires (all separate objects, own collections):** **BG Camp Outfit** (Pants, Shirt, Shoes), **BG Underwear** (Bra, Panties), **Lingerie** (Bra, Panties), **Extras** (Heels, Stockings A, Stockings B).
- **Accessories:** heels, stockings ×2 — itemized above.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** ✅ companion textures file **downloaded 2026-12-08** (`shadowheart_textures_alpha1_TSiglvk.zip`, 475,897,476 B, sha256 82b78c2541167a3148a2a30c2915ad1d1838722438994d2e3786e076fab90f9c; 105 files) — extracted beside the model; all 71 images in the export copy resolve, 0 missing. In repo at `binaries-pieces/shadowheart-textures/` (23 pieces + manifest).
- **Game wiring (updated 2026-12-08, later session):** D0 GLB **re-exported with the real textures** — project `models/shadowheart.glb` is now 202,907,600 B with **24 real images embedded** (was a 64.6 MB grey-placeholder build, 4 images). Preservation re-verified on the new GLB: 516/516 joints; shape keys Body 746 / Eyebrows 52 / Eyelashes 76 / Eyes 1 / Mouth 6 / Tear 52 / Hair 0 = 933 MATCH. **Godot import PASS** (`.glb.import` exists). In-engine capture: `ingame-d0-shadowheart.png` — textures live in-engine; two engine-side defects open with the wiring lane: skin reads flat glossy pink + white eyes in-engine (Blender render with the same textures is correct), and the arms rest rotated behind the body plane in-engine vs a correct A-pose in the file.

## 3. Doesn't have
- Alpha 7 (latest) — Patreon-gated; the league file is Alpha 5.
- An in-engine material/rest-pose fix (above) — engine-side, with the wiring lane.

## 4. Can be added (from what we hold)
- **Attire system:** registered — `league/data/attires/shadowheart.json` exists (D0 + BG Camp / BG Underwear / Lingerie / Extras as separate swappable sets, built by the signing-wiring lane); Salem Witches kit set exists in `kits-logos/salem-witches/` ready for her reskins.
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set.
- **Donor value:** her 747-key set with the full GP genital system makes her an anatomy/dial donor candidate under the harvest standard (alongside Yennefer CC0 and Roku gifdoozer ND-flagged).
- **Donor features (additive, physique-locked):** physics settings from the Roku (gifdoozer) BoneDynamics standard to drive her collision cage.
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
  - **Her fit:** Blender-chain packages drive her cage at build; Jolt at runtime.

## 5. Spectrum filing
- **Lane:** slim athletic · **Ethnicity presentation:** white/European — `SPECTRUM_FILING.md`, picture-judged. PASS (file) — bare + anatomy confirmed.
