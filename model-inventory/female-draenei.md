# Female Draenei — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`) — downloaded via the cloud-browser re-pull, SHA-256 re-hashed from the saved bytes on this machine (exact match with the listing checksum), inspected headless in Blender 4.2.9. D0 default render: `~/workspace/xxxsl-review/signings2/d0-draenei.png`.

## 1. Identity
- **Name:** Female Draenei (World of Warcraft)
- **Maker / source:** Mustard, "[World of Warcraft] Female Draenei" (Gen 1) v7 · SmutBase project e28f008c-192f-4e74-afbe-aab49b5667a3 (`female_draenei_v7.blend`, 305,856,824 B + companion `rig_tools.zip`, the Mustard rig-tools addon)
- **Licence:** ⚠️ **CC BY-NC-ND 4.0 — ND FLAG**: wires and plays locally, **ship-blocked pending maker permission** (same status as Menat and the Rokus)
- **Base family:** custom Mustard build (Blender, Auto-Rig Pro-style control rig)
- **State:** in repo (`binaries-pieces/female-draenei` + manifest) — **Sleepy Hollow Mythics**, monster-girl lane (boss pick 2026-12-08)

## 2. Comes with (file evidence)
- **Body + anatomy:** **the file contains no clothing meshes at all — the bodies are bare by construction.** Main body mesh `Female Draenei` (19,593 v / 39,150 polys) carries a dedicated **`DraeneiF_Gens` material slot with 2,530 polys of genital geometry** and **59 shape keys**, ~19 of them genital/anatomy keys (PussyOpenL, PussyOpenWideL, PussyA1/A2, PussyB1L/B2L, PussyC1L/C2L, PussyD1/D2, PussyDown/Up/In, AnusOpen/Down/Up/In, LabMinoraSml, LabMinoraOff), plus NipplesOff/Small, Breast1–5, body morphs (Waist/Hips/Pelvis/Butt/Pregnant/Bulge) and a facial set (lids, brows, cheeks, smile/sad/kiss, mouth). **D0 bare: PASS, complete (file level).**
- **Variants in the same file:** standard body (59 keys); a Futa body variant (66 keys, own Futa/Glans slots — the variant left visible in the saved file state; not the league build); a full **Lightforged** skin-variant body (56 keys, own `LightforgedF_Gens` slot) + its Futa variant (64 keys); a Gold Skin overlay mesh; separate Eye L/R meshes.
- **Rig / toolchain:** main armature `Female Draenei_rig`, **634 bones** (ARP-style control rig, IK/FK, tail bones, dedicated breast bones `c_breast_01/02.l/r`); anatomy is shape-key driven (no genital bones — Mustard's standard). Plus a 31-bone bend-helper armature and three hair armatures.
- **Animations / poses shipped:** none recorded in the file.
- **Physics package shipped:** dedicated breast bones (`c_breast_01/02.l/r`) ship in her rig; no solver setup recorded beyond that.
- **Shape keys / morphs:** 59 on the league (standard) body — anatomy + body morphs + facial set, itemized above.
- **FACS / expressions:** facial key set in the 59 (lids, brows, cheeks, smile/sad/kiss, mouth).
- **Physics in file:** dedicated breast bones in the rig; no simulation data recorded beyond that.
- **Hair:** `Draenei Hair` on its own 60-bone armature + two Lightforged hair variants.
- **Outfits / attires:** **none** — no clothing meshes in the file at all. All attire comes from the attire system (§4).
- **Accessories:** Horse Shoes and Lightforged Rune 1–5 as separate small meshes.
- **Makeup:** UNKNOWN. **Tattoos:** Lightforged runes are separate meshes (above), not skin tattoos.
- **Skins / textures:** standard + Lightforged skin-variant bodies + Gold Skin overlay mesh in-file.

## 3. Doesn't have
- Any clothing/attire in the file (bare by construction — attire is 100% system-supplied).
- Ship rights — ND licence (above).
- No attire-system JSON yet (attire lane index has no female-draenei entry as of this inventory) — wiring owed.
- No genital bones (anatomy is shape-key driven — a design fact, not a defect).

## 4. Can be added (from what we hold)
- **Attire system:** registration owed (above); Mythics kit set in `kits-logos/sleepy-hollow-mythics/` ready for her reskins; per-body fitting rules apply (her body is a non-human monster-girl build — landmark/segment fitting, never uniform scale).
- **Animations:** CMU batches via the universal retarget system (batch 1 complete; batch 2 landing); UAL1 battle set. Her rig carries tail bones the human sets don't use.
- **Donor features (additive, physique-locked):** physics settings from the Roku (gifdoozer) BoneDynamics standard for her breast-bone chains. ⚠️ Provenance rule: her own features are ND-flagged and never silently spread.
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
  - **Her fit:** Blender-chain packages apply to her breast/hair/tail chains at build; Jolt at runtime. ND provenance rule applies to anything harvested FROM her.

## 5. Spectrum filing
- **Lane:** monster-girl, mid curvy · **Ethnicity presentation:** pale/white Lightforged-style, horns/hooves — `SPECTRUM_FILING.md` (filed from the maker's render; the file-level check above now supersedes the filing's "file check on landing" note). **PASS (file-confirmed)** — proven bare with anatomy; ND ship-block.
