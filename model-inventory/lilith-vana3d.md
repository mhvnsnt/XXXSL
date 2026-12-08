# Lilith (Vana3D, Diablo IV v2.0) — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/lilith.json`. **Identity note:** she is the Vana3D alternative the boss was shown — she is **not** the registry's pinned Lilith (that entry's URL was wrong; the registry Lilith/Urgarulga entry and the SmutBase Batch D "Lilith REWORK" are separate records).

## 1. Identity
- **Name:** Lilith (Diablo IV)
- **Maker / source:** Vana3D · SmutBase project b7d254c8-4704-4a3d-a103-4287a9ad4c63, "Lilith (Diablo 4) v2.0" (`Lilith_V2.0.blend` + `textures_v2.0` zip, 57 UDIM texture files)
- **Licence:** **CC BY 4.0** (per listing)
- **Base family:** custom build (Blender, MHX-style rig). The package's alternate `Lilith_Body_Futa` mesh carries a Dick material — that is not female anatomy and not the league build; the Fem body is documented here.
- **State:** in repo (`binaries-pieces/lilith` + `binaries-pieces/lilith-textures`) — HellHounds pick-list alternative (roster record: Lilith (Diablo 4 v2.0), The HellHounds, IN FLIGHT → landed)

## 2. Comes with (file evidence)
- **Body:** complete `Lilith_Body_Fem` (24,339 v) under a fully separate outfit. **Bare: YES. Nude-detailed: NO** (see §3).
- **Rig / toolchain:** `Lilith_RIG`, 697 bones (MHX-style, GZM widget set). Not a statue.
- **Animations / poses shipped:** none recorded in the file.
- **Physics package shipped:** none recorded in the file (breast movement is JCM keys, not simulation).
- **Shape keys / morphs:** face FACS, breast JCMs, and Thin_Shape / Top_Squish_THICC body keys. No genital keys (see §3).
- **FACS / expressions:** face FACS present (itemized count UNKNOWN).
- **Physics in file:** none recorded (breast movement is JCM keys, not simulation).
- **Hair:** not separately itemized in the inspection — UNKNOWN.
- **Outfits / attires:** outfit fully separate objects in the `Clothes` collection: Lilith_Corset, Lilith_Gown, Lilith_Loincloth, Lilith_Top, Lilith_Sleeves, Lilith_Shoulderpads, Lilith_Veil_Head, Lilith_Veil_Shoulders — plus Wings, Tail and Spine as separate meshes over the body.
- **Accessories:** veil pieces, shoulderpads — itemized above; wings/tail/spine are body-adjacent separate meshes.
- **Makeup:** UNKNOWN. **Tattoos:** none recorded.
- **Skins / textures:** 57 UDIM texture files landed (`binaries-pieces/lilith-textures`).

## 3. Doesn't have
- **No genital anatomy on the Fem body** — no genital material slot, no genital shape keys, no gens object; underneath is smooth. Same maker as Marisa, whose Fem body *does* carry VaginaOpen/AnusOpen keys, so the omission is real, not a maker habit. League class **B**: playable after a gens component build; as-is, bikini-standard only. **Verdict: layers + rig PASS, nude-anatomy FAIL on the Fem body as downloaded.**
- No shipped physics.
- ⚠️ Her D0 render on file (`d0-lilith.png`) would not render in the spectrum-filing audit — build filing rests on the group picture, not that render.

## 4. Can be added (from what we hold)
- **Gens component build (the named fix):** class-B graft — repo component library not yet landed, PROVISIONAL. Cleanest in-library anatomy donor by licence: Yennefer's CC0 full genital system (383 keys); also Shadowheart (747 keys, 66 genital) and the G8F DAZ gens set carried in-file by Katarin/Menat.
- **Attire system:** `league/data/attires/lilith.json` — 1 attire set registered (originals + team reskins); HellHounds kit set in `kits-logos/hellhounds/`.
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set.
- **Donor features (additive, physique-locked):** physics standard from Roku (gifdoozer) BoneDynamics; expression depth from Valentina/Roku donors if her FACS set proves thin at wiring.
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
  - **Her fit:** Blender-chain packages apply at build (wings/tail chains included); Jolt at runtime.

## 5. Spectrum filing
- **Lane:** VISUAL UNVERIFIED for build (head/shoulders close-up only on file — `SPECTRUM_FILING.md` §2); demon/succubus type (horns, wings, tail in-file). CONDITIONAL class B — bare body yes, smooth underneath, gens owed. CC BY.
