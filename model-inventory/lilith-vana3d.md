# Lilith (Vana3D, Diablo IV v2.0) — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`), attire data `league/data/attires/lilith.json`. **Identity note:** she is the Vana3D alternative the boss was shown — she is **not** the registry's pinned Lilith (that entry's URL was wrong; the registry Lilith/Urgarulga entry and the SmutBase Batch D "Lilith REWORK" are separate records).

## 1. Identity
- **Name:** Lilith (Diablo IV)
- **Maker / source:** Vana3D · SmutBase project b7d254c8-4704-4a3d-a103-4287a9ad4c63, "Lilith (Diablo 4) v2.0" (`Lilith_V2.0.blend` + `textures_v2.0` zip, 57 UDIM texture files)
- **Licence:** **CC BY 4.0** (per listing)
- **Base family:** custom build (Blender, MHX-style rig). The package's alternate `Lilith_Body_Futa` mesh carries a Dick material — that is not female anatomy and not the league build; the Fem body is documented here.
- **State:** in repo (`binaries-pieces/lilith` + `binaries-pieces/lilith-textures`) — HellHounds pick-list alternative (roster record: Lilith (Diablo 4 v2.0), The HellHounds, IN FLIGHT → landed)

## 2. Comes with (file evidence)
- **Body:** complete `Lilith_Body_Fem` (24,339 v) under a fully separate outfit. **Bare: YES. Anatomy geometry: PRESENT at vertex-group level** (≈2,700 verts of modeled genital geometry — verdict corrected by the 2026-12-08 toolchain audit; see §3). Nude-*detailed* (genital material/morph layer): NO.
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
- **CORRECTED (toolchain audit, 2026-12-08): the Fem body HAS modeled genital anatomy at vertex-group level** — Vagina 947 v, Clitoris 368, Labia Majora 96+56 (L) / 89+53 (R), Small Labia 270/132/108/92 (L) and 229/127/93/77 (R), ≈2,700 verts in one tight pelvis volume; the same groups on `Lilith_Body_Futa` are ~empty (0–4 v), proving the Fem assignments are real geometry. The earlier "no genital anatomy / smooth underneath" line was a method error (material slots, shape keys and objects were checked; vertex groups never were — and the modeled state is closed and flush, so renders read smooth). What she genuinely lacks: **no genital material slot** (pelvis polys use the Torso/Legs skin materials) and **no genital shape keys**, plus **193 invalid DAZ drivers** referencing genital morph properties that do not exist in the file — the morph control layer was never included. League class **B** on the missing material/morph layer only. **Verdict: layers + rig PASS; anatomy geometry PRESENT, materials/morphs ABSENT.** A gens build for her is a texture + morph upgrade on existing geometry, not a from-zero graft.
- No shipped physics.
- ⚠️ Her D0 render on file (`d0-lilith.png`) would not render in the spectrum-filing audit — build filing rests on the group picture, not that render.

## 4. Can be added (from what we hold)
- **Gens detail build (the named fix):** NOT a graft — her genital geometry already exists (see §3). The build is the missing material/morph layer: a dedicated genital material slot + texture, genital shape keys (open/close set) driven on her existing vertex groups, and working controls replacing the 193 dead DAZ drivers. Donor references for the morph layer: Yennefer's CC0 genital key set (383 keys), Shadowheart (747 keys, 66 genital), and the G8F DAZ gens set carried in-file by Katarin/Menat.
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
- **Lane:** VISUAL UNVERIFIED for build (head/shoulders close-up only on file — `SPECTRUM_FILING.md` §2); demon/succubus type (horns, wings, tail in-file). CONDITIONAL class B — bare body yes, anatomy geometry present (vertex-group proven, toolchain audit 2026-12-08), genital material/morph layer owed. CC BY.
