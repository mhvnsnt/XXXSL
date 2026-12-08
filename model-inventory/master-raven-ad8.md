# Master Raven (AD-8 retail port) — model inventory

> 🗑️ **DELETED 2026-12-08** under the anatomy rule (boss order 11:01: versions without anatomy / with missing parts are deleted). Repo binaries and manifests git-rm'd in commit `b55898f`; local files moved to recoverable trash. **The live Master Raven is the Shinteo G8F version — see `master-raven-shinteo.md`.** Everything below is the historical inspection record of the deleted version, kept as the record of what the file was.

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/master_raven.json` (data-only, ND). **This entry is the AD-8 Tekken 7 retail port. The Shinteo G8F version is a different model with its own entry (`master-raven-shinteo.md`) and supersedes this port as the league build.**

## 1. Identity
- **Name:** Master Raven (Tekken 7)
- **Maker / source:** AD-8 Renders · Open3DLab project 267c45d4-2125-40fc-b3f2-90f2251f859d (`Tekken_7_Master_Raven_Blender_Model_Ported_by_AD-8_Renders.zip` → `T7 Master Raven ARP rig.blend` (inspected) + `T7 Master Raven No rig.blend` + full T7 texture set)
- **Licence:** ⚠️ **CC BY-NC-ND 4.0 — ND: SHIP-BLOCKED** without the maker's permission (same status as Menat and the Rokus)
- **Base family:** retail game model port (Tekken 7), Auto Rig Pro build
- **State:** 🗑️ **DELETED 2026-12-08** (commit `b55898f`; local copies in recoverable trash) — was filed Florida Fighters slot 6 in the D0 record; the slot's live model is the Shinteo G8F version (`master-raven-shinteo.md`)

## 2. Comes with (file evidence)
- **Body:** game-style split parts (Head / Eyes / Teeth / Lip / Inner Mouth separate; skin carried on the outfit meshes' skin material slots). Outfits swap cleanly, but **there is no nude body mesh** — under the outfits is the retail game body.
- **Rig / toolchain:** fully rigged — Auto Rig Pro rig, 595 bones (+ original game armature 260 bones; hair armatures 6–11 bones each). Not a statue.
- **Animations / poses shipped:** none recorded in the file.
- **Physics package shipped:** none recorded in the file.
- **Shape keys / morphs:** none recorded for anatomy; full count UNKNOWN.
- **FACS / expressions:** not recorded — UNKNOWN.
- **Physics in file:** none recorded.
- **Hair:** 6+ hair variants.
- **Outfits / attires (4 fully separate object sets):** Main, Suit, Futuristic, and Bikini (bra/lower/sandals/necklaces).
- **Accessories:** 4 glasses sets; bikini-set necklaces/sandals.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** full T7 texture set landed with the file.

## 3. Doesn't have
- **No nude body mesh and no genital geometry or morphs anywhere** — fails the league nude-capability point as-is; gens component build required (class B).
- Ship rights — ND licence (above).
- ⚠️ The D0 render on file (`d0-master-raven.png`) is broken (a lone upside-down head) per the spectrum-filing audit — not usable as evidence; re-run owed.

## 4. Can be added (from what we hold)
- **Superseded and deleted:** the league build for this character is the Shinteo G8F version (`master-raven-shinteo.md`), which passes the bare-base leg and carries no ND clause. This port was deleted 2026-12-08 (see banner); it no longer exists in the repo or the working library.
- **Attire system:** `league/data/attires/master_raven.json` — 7 attire sets registered, **data-only flagged** (ND).
- **Animations:** CMU batches via the universal retarget system; UAL1 battle set.
- **Gens build (if this port were ever used):** class-B graft, PROVISIONAL pending the repo component library; cleanest graft source by licence is Yennefer's CC0 genital system.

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
  - **Her fit:** Superseded by the Shinteo version for the league build; if this port were wired, Blender-chain packages + Jolt would apply. ND flag stands.

## 5. Spectrum filing
- **Lane:** mid athletic · **Ethnicity presentation:** Black — `SPECTRUM_FILING.md`, picture-judged. PARTIAL (file) — no nude body, ND ship-blocked.
