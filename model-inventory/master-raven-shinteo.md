# Master Raven (Shinteo G8F version) — model inventory

Evidence basis: file-level DAZ package inventory 2026-12-08 (`D0_CHECKS.md`). **This is the league build for Master Raven** — it supersedes the AD-8 retail port (`master-raven-ad8.md`).

## 1. Identity
- **Name:** Master Raven (Tekken 7)
- **Maker / source:** Shinteo · DeviantArt, "Master Raven for G8F and G8.1F" (2022-11-07), https://www.deviantart.com/shinteo/art/Master-Raven-for-G8F-and-G8-1F-935979031 (`master-raven-shinteo.zip` → DAZ content tree, 115 files: 15 .duf, 24 .dsf, 76 texture images)
- **Licence:** maker's free-download terms ("All models are free to download"), **no ND clause** — the AD-8 port's ND ship-block does **not** carry to this version. ⚠️ The G8F base content carries the open DAZ §4 Interactive Licence question shared by all G8F girls.
- **Base family:** DAZ Genesis 8 Female / 8.1 Female character pack (character presets load `Genesis8Female.dsf` and apply Shinteo's `Master Raven Body Morph.dsf` + `Master Raven Head Morph.dsf`)
- **State:** in repo (`binaries-pieces/master-raven-shinteo`) — Florida Fighters slot 6, pulled on the boss's pick from the alt-version hunt

## 2. Comes with (file evidence — DAZ package inventory)
- **Body + anatomy:** the G8F base figure is a complete nude body by construction; character presets `Master Raven.duf` / `Master Raven G8.1F.duf`. **Bare base / layers: PASS.** Anatomy caveat in §3.
- **Rig / toolchain:** fully rigged — the G8F/G8.1F skeleton, via the standard DAZ→Blender port step (nothing Blender-ready out of the box; same format class as Caldreth's SFM caveat).
- **Animations / poses shipped:** none in the DAZ pack (poses/animations are a port-time step).
- **Physics package shipped:** none in the DAZ pack.
- **Shape keys / morphs:** Shinteo's own Body Morph + Head Morph .dsf files. Full dial inventory beyond those: UNKNOWN (DAZ package inventory level).
- **FACS / expressions:** G8F standard via the base figure at port; no pack-specific set recorded — UNKNOWN.
- **Physics in file:** none in the DAZ pack (physics is built at port time for G8F girls).
- **Hair:** Hair included as its own DUF piece.
- **Outfits / attires:** her T7 outfit as DAZ wardrobe, every piece its own DUF — Suit, Cape, Glove, Mask, Scabbard, Sword — plus Katana weapon, Skin MAT and Wearable presets. Fully separate and removable, nothing fused.
- **Accessories:** mask, scabbard, katana/sword — itemized above.
- **Makeup:** Skin MAT preset included; makeup options beyond that UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** 76 texture images in the tree.

## 3. Doesn't have
- **No genital morphs are included in this pack, and none are referenced anywhere in it** — full filename + content scan of every .duf/.dsf (genital / PBMGens / PBMAnus / new_gens / Anatomical Elements) returned zero hits. Unlike Katarin/Menat, whose landed .blend files carry the DAZ genital morph set in-file. The anatomy leg is met only via the separate standard DAZ G8F Anatomical Elements / gens add-on applied to the same base figure at port time — **not in this zip**.
- Nothing Blender-ready out of the box (DAZ→Blender port step required).

## 4. Can be added (from what we hold)
- **DAZ G8F Anatomical Elements / gens add-on at port time** — the named route that closes her anatomy leg on the same base figure (the add-on itself is not a landed repo component; status: named, not in hand as a repo file).
- **Attire system:** the attire lane's `master_raven.json` was built against the port's data (7 sets, data-only/ND) — the Shinteo version's wardrobe pieces (Suit/Cape/Glove/Mask/Scabbard/Sword + katana) register as her originals under the same attire structure when her port is built; Florida Fighters kit set in `kits-logos/florida-fighters/`.
- **Animations:** CMU batches via the universal retarget system; UAL1 battle set (applied at the Blender port).
- **Donor features (additive, physique-locked):** physics built at port from the Roku (gifdoozer) BoneDynamics donor standard; expressions from the G8F FACS pool (Menat/Katarin carry ~200 FACS + JCM keys on the same base family).
- **Components:** SY 200 G8 morph set in hand (G8F dials, pilot-proven additive) at `~/workspace/xxxsl-acquisition/components/sy200-g8/`; repo component library not yet landed — PROVISIONAL.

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
  - **Her fit:** DAZ soft-body data (Genesis 8, in-repo) + Blender-chain packages at the DAZ→Blender port; Jolt at runtime.

## 5. Spectrum filing
- **Lane:** mid athletic · **Ethnicity presentation:** Black — `SPECTRUM_FILING.md`, picture-judged (maker's own promo). PASS bare base (file); gens via DAZ add-on at port.
