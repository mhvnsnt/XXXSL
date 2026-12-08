# Gerudo pack (5 girls) — model inventory

> 🗑️ **DELETED 2026-12-08** under the anatomy rule (boss order 11:01: versions without anatomy / with missing parts are deleted). Repo binaries and manifests git-rm'd in commit `b55898f`; local files moved to recoverable trash. **The Gerudo slot is now a GAP:** the only Gerudo-family model remaining is Shinteo Urbosa (complete G8F body, genital morphs only via the DAZ gens add-on at port), and hunts for an anatomy-complete Gerudo continue. Everything below is the historical inspection record of the deleted version, kept as the record of what the file was. ⚠️ Correction (2026-12-08): the corrected D0 render superseded the object-list inspection in §2 — the "body" was disconnected patches (upper arms, abdomen/pelvis section, feet; no chest, thighs or calves in the skin mesh), not a complete body; see `ANATOMY_SWAP_REPORT.md` and `DECISIONS.md`.

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/gerudo_1.json` … `gerudo_5.json`. One file covers all five girls in the pack; per-girl differences beyond body/rig copies are not distinguished in the file.

## 1. Identity
- **Names:** 5 girls in collections named only `gerudo 1` … `gerudo 5` in-file. The project adoption labels **Savera = Gerudo Lady 1** and **Tamira = Gerudo Lady 2** map to gerudo 1 and gerudo 2 by adoption record only — **the maker never named them in the file**; any of the five could carry either name.
- **Maker / source:** deadvnytri · Open3DLab project 3044ff80-c967-4bbc-b64f-6864eba79843, "Gerudo Girls Pack - Ocarina of Time Remake" (`Gerudo_pack_JTFrLZu.blend`)
- **Licence:** **CC0** — clean to ship
- **Base family:** custom builds (Blender), one body + rig copy per girl
- **State:** 🗑️ **DELETED 2026-12-08** (commit `b55898f`; local copies in recoverable trash) — was a Mythics adoption batch (attire data: Sleepy Hollow Mythics, gerudo_1–5). The Gerudo slot is a **GAP**; only Shinteo Urbosa remains in the family (complete body, gens-at-port) and hunts continue

## 2. Comes with (file evidence, per girl)
- **Body:** `Skin_Body` mesh (9,543–14,374 v) per girl, every garment a separate object — but **NOT a complete body**: connectivity analysis (toolchain audit, 2026-12-08, `TOOLCHAIN_AUDIT.md`) shows gerudo 1's Skin_Body (9,543 v, only 3,428 polys / 5,542 edges) fragments into **230+ disconnected islands** at any weld tolerance (largest island 194 v: two upper-arm sections, an abdomen/pelvis section, feet, finger fragments; **no chest, thighs, calves or forearms are modeled**). As published it is a set of exposed-skin patches, not a continuous body. **Bare: NO (no complete body). Nude-detailed: NO** (see §3).
- **Rig / toolchain:** fully rigged ×5 — each girl has her own armature (179–224 bones) plus a full rig copy (688–733 bones). Not statues.
- **Animations / poses shipped:** none recorded in the files.
- **Physics package shipped:** none recorded in the files.
- **Shape keys / morphs:** **zero shape keys** on the bodies.
- **FACS / expressions:** none recorded (no keys) — effectively absent.
- **Physics in file:** none recorded.
- **Hair:** hair systems as separate objects.
- **Outfits / attires (per girl, separate objects):** Pants_Bf trousers, FaceVeil + chain, Arm_Gaiter cloth wraps, Arm_Armor, ArmRing jewelry, SeeThrough tops, swords.
- **Accessories:** face veil + chain, arm rings, swords.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** landed with the file; per-girl texture detail UNKNOWN beyond the pack inventory.

## 3. Doesn't have (the pack's defining gap)
- **No complete body and no genital anatomy anywhere in the file** — the Skin_Body is disconnected skin patches (230+ islands, see §2), and there is no genital material slot, no genital geometry, zero shape keys. A gens component build cannot fix this: there is no continuous body to graft onto. As-is they meet the bikini/swimsuit standard only (the patches cover what the outfits expose). **Verdict: layers + rigs PASS; bare-body FAIL, nude-anatomy FAIL.**
- No morphs or expressions of any kind.
- No shipped physics.
- ⚠️ The D0 render on file (`d0-gerudo.png`) is broken (disassembled parts) per the spectrum-filing audit — not usable as body evidence; re-run owed.

## 4. Can be added (from what we hold)
> Historical — the pack is deleted; no additions will be built on this version. The gens graft below was the planned fix and is moot; the slot is a GAP and hunts continue (see banner).

- **Gens component build (the named fix, moot — pack deleted):** the class-B gens graft — component library not yet landed in repo, so the graft source is PROVISIONAL; the in-library anatomy donors with complete genital systems are Yennefer (383 keys incl. full genital system, **CC0** — cleanest licence for a graft source), Shadowheart (747 keys, 66 genital) and Roku (gifdoozer) (122 anatomy keys, ND-flagged — provenance rule bars silent spread of ND features).
- **Attire system:** `league/data/attires/gerudo_1.json` … `gerudo_5.json` — 1 attire set each registered (originals + team reskins); Mythics kit set in `kits-logos/sleepy-hollow-mythics/`.
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set.
- **Donor features (additive, physique-locked):** expressions + dials from the G8F-class donors do not map directly onto these custom bases; harvest-standard delta mapping applies. Physics standard: Roku (gifdoozer) BoneDynamics.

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
  - **Her fit:** Blender-chain packages apply per girl at build; Jolt at runtime. (The gens graft in §4 is the prior fix — physics wiring follows it.)

## 5. Spectrum filing
- **Lane:** slim athletic (pack-level; individuals share body type in the picture) · **Ethnicity presentation:** tan skin, red hair (fantasy Gerudo) — `SPECTRUM_FILING.md`, picture-judged. CONDITIONAL class B, CC0.
