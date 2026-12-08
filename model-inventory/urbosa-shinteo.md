# Urbosa (Shinteo G8F version) — model inventory

Evidence basis: file-level DAZ package inventory 2026-12-08 (`D0_CHECKS.md`). She supersedes the smooth-bodied CC0 Gerudo pack as the Gerudo champion; the Sketchfab-queued Urbosa is the retail BOTW game mesh (no nude body — not this model).

## 1. Identity
- **Name:** Urbosa (Breath of the Wild)
- **Maker / source:** Shinteo · DeviantArt, "Urbosa for G8F and G8.1F" (2021), https://www.deviantart.com/shinteo/art/Urbosa-for-G8F-and-G8-1F-891663970 (`urbosa-shinteo.zip` → DAZ content tree, 133 files: 27 .duf, 40 .dsf, 66 texture images)
- **Licence:** maker's free-download terms (all-models-free policy), no ND clause. ⚠️ Same open DAZ §4 Interactive Licence question on the G8F base content as the other G8F girls.
- **Base family:** DAZ Genesis 8 Female / 8.1 Female character pack (presets `Urbosa.duf` / `Urbosa G8.1F.duf` + `Urbosa Body Morph.dsf` + `Urbosa Head Morph.dsf`)
- **State:** in repo (`binaries-pieces/urbosa-shinteo`) — Gerudo champion slot, Sleepy Hollow Mythics (roster record: IN FLIGHT → landed 2026-12-08, repo count 18 → 19 of 289 at landing)

## 2. Comes with (file evidence — DAZ package inventory)
- **Body + anatomy:** complete nude G8F base figure by construction, with Shinteo's body/head morphs applied. **Bare base / layers: PASS.** Anatomy caveat in §3.
- **Rig / toolchain:** fully rigged — the G8F/G8.1F skeleton, via the standard DAZ→Blender port step.
- **Animations / poses shipped:** none in the DAZ pack (port-time step).
- **Physics package shipped:** none in the DAZ pack.
- **Shape keys / morphs:** Shinteo's Body Morph + Head Morph .dsf files; full dial inventory beyond those UNKNOWN (package-inventory level).
- **FACS / expressions:** G8F standard at port; no pack-specific set recorded — UNKNOWN.
- **Physics in file:** none in the DAZ pack (built at port time).
- **Hair:** Hair included as its own piece.
- **Outfits / attires:** the BOTW outfit as DAZ wardrobe in **11 separate clothing DUFs** — Top, Skirt, Panty, Shoes, Shoulder Pads, Bracelet, Earring, Headband, Necklace, Rings, Sheath — plus Hair, Skin MAT, Wearable presets. Fully separate and removable over the nude base.
- **Accessories / weapons:** 4 weapons — Daybreaker Shield, Gerudo Scimitar, Moonlight Scimitar, Scimitar of the Seven; jewelry itemized above.
- **Makeup:** Skin MAT preset included; beyond that UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** 66 texture images in the tree.

## 3. Doesn't have
- **No genital morphs are included in this pack, and none are referenced anywhere in it** (same filename + full .duf/.dsf content scan as Master Raven Shinteo: zero hits). The anatomy leg rests on the separate standard DAZ G8F Anatomical Elements / gens add-on on the same base figure at port time — not in this zip, not referenced by it.
- Nothing Blender-ready out of the box (DAZ→Blender port step required).

## 4. Can be added (from what we hold)
- **DAZ G8F gens add-on at port time** — the named route for her anatomy leg (not a landed repo file; named, not in hand).
- **Attire system:** her 11 wardrobe DUFs register as originals under the attire structure at port; Mythics kit set in `kits-logos/sleepy-hollow-mythics/`. (The landed `gerudo_1..5.json` attire files belong to the Gerudo pack girls, not to her.)
- **Animations:** CMU batches via the universal retarget system; UAL1 battle set (at the Blender port).
- **Donor features (additive, physique-locked):** port-time physics from the Roku (gifdoozer) BoneDynamics standard; G8F FACS pool from Menat/Katarin (~200 keys, same base family).
- **Components:** SY 200 G8 morph set in hand (G8F dials) at `~/workspace/xxxsl-acquisition/components/sy200-g8/`; repo component library not yet landed — PROVISIONAL.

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
  - **Her fit:** DAZ soft-body data (Genesis 8, in-repo) + Blender-chain packages at port; Jolt at runtime.

## 5. Spectrum filing
- **Lane:** muscular · tall · **Ethnicity presentation:** brown skin, red hair (fantasy Gerudo) — `SPECTRUM_FILING.md`, picture-judged on her own picture (she is NOT covered by the Gerudo pack's slim-athletic filing — different model). PASS bare base (file); gens via DAZ add-on at port.
