# Thicc Spooky — model inventory

Evidence basis: file-level inspection 2026-12-08 (`D0_CHECKS.md`) — downloaded via the live-browser trawl lane, archive SHA-256 re-hashed from the saved bytes on this machine (exact match with the listing-published checksum), inspected headless in Blender 5.3.1, with a key-displacement analysis and an anatomy proof render. D0 default render: `~/workspace/xxxsl-review/signings2/d0-thicc-spooky.png`.

## 1. Identity
- **Name:** Thicc Spooky (Spooky, Spooky's Jump Scare Mansion)
- **Maker / source:** VoidWillow, "Thicc Spooky (SJSM)" · SmutBase project 417479ef-fdc3-4e19-bea9-d41d58ce7639 (`SpookyV1.7z`, 9,018,222 B, SHA-256 `410f7c66…e4cc3b13` — matches listing)
- **Licence:** **CC BY 4.0** — clean to ship
- **Base family:** custom Blender build (Rigify rig, toon-shaded ghost character)
- **State:** in repo (`binaries-pieces/thicc-spooky` + manifest) — monster-girl lane, boss get order 2026-12-08

## 2. Comes with (file evidence)
- **Body + anatomy:** **PASS, complete (file level).** One `Body` mesh (19,612 v / 19,584 polys, single `Body` material — no separate genitalia slot) with **45 shape keys**, 14 of them genital/anatomy keys (Pussy Close/Open/Hole Open/Hole Close/Inner Hole Close/Super Inner Hole Close/Pull/Push; Anus Open/Close/Pull/Push/Spread L/Spread R). Modeled anatomy proven by displacement analysis (`Pussy Open`: 2,434 verts, pelvis-localized; `Anus Open`: 1,427 verts) and by proof render with `Pussy Open` at 1.0 showing a modeled opening with interior geometry (`~/workspace/xxxsl-acquisition/thicc-spooky/anatomy-proof-pussy-open.png`).
- **Design fact:** she is a **ghost — no legs**; the body tapers to a tail point below the hips. Floating/monster-girl use; leg-driven locomotion does not apply as-is.
- **Rig / toolchain:** Rigify armature `Ghost`, **529 bones** (full widget/WGT sets ship in the file; `rig2_ui.py` panel script included).
- **Shape keys / morphs:** 45 on the body — anatomy set (above) + physique dials (**Inflate/Preg, Thigh Definition, Butt Size, Boob Size**) + mouth set (9: Closed, D, Smile, Smile Closed, Frown, BJ, BJ Size, BJ Lip Pull, BJ Lip Push) + eyelid set (14) + cheek puffs + claw-finger keys.
- **FACS / expressions:** mouth + eyelid shape-key set (above); no viseme set recorded.
- **Animations / poses shipped:** **none** (0 actions in file).
- **Physics package shipped:** **none** (no rigid bodies, particles, or sim data in file).
- **Hair:** `Hair` mesh (2,147 v, `Toon Hair` material, 42 vertex groups, subdivision + armature modifiers) — separate.
- **Outfits / attires:** **one piece** — `Dress` (9,884 v, own `Cloths` material), a separate mesh over the bare body; nothing fused.
- **Accessories:** none. Eyes are separate meshes (`EyeL` / `EyeR` with lattice deformers; a duplicate unused `Eyes` object also sits in the file), `Tongue` separate.
- **Makeup:** none recorded (toon face). **Tattoos:** none.
- **Skins / textures:** 4K body colour + roughness, 4K cloth colour + roughness, 1K eye texture (external PNGs, shipped in the archive's `Spooky Textures/` folder).

## 3. Doesn't have
- Legs — ghost-tail design (see §2); any mode needing leg locomotion needs a design decision, not a file fix.
- Shipped animations or physics of any kind.
- A separate genitalia material slot (anatomy is modeled in-mesh without one — a construction difference, not an anatomy gap).
- More than the one dress — her wardrobe is system-supplied (§4).

## 4. Can be added (from what we hold)
- **Attire system:** registration owed; the dress is her original piece (originals kept + reskins rule applies). Ghost-tail fitting: attire work is torso/upper-body only by design.
- **Animations:** CMU/UAL sets via the universal retarget system target humanoid leg chains — her floating body needs a hover/float treatment (Midna's shipped Float-Idle set is the in-library precedent for a floating character).
- **Physics packages we hold (addendum 2026-12-08) — slated for ALL league models** per the standing work order in `ALL_MODELS_PHYSICS_RIGGING.md`, fetched + verified in `LANE2_PHYSICS.md` and held at `~/workspace/xxxsl-work/refetch/physics/` unless noted in-repo: Jolt 5.5.0 (Godot runtime) · Wiggle Bones · EXea Jiggle · Jiggle Physics for Blender · JiggleArmature · JiggleKit Free · Molecular+ · MMD 9.32 + blender_mmd_tools · in-repo: active-ragdoll, bounded_buoyancy, VRM spring_bone1, DAZ soft-body data, cloth_drape, ragdoll-kitten; boss's blend-physics-playground set. Donor standard: Roku (gifdoozer)'s shipped BoneDynamics setup.
  - **Her fit:** hair/soft-body chains at build via the Blender-chain packages; Jolt at runtime. CC BY — her own features carry no provenance restriction.

## 5. Spectrum filing
- **Lane:** monster-girl (ghost) · **Build:** curvy/thick upper body, wide hips tapering to a ghost tail · **Presentation:** pale blue-white skin, blue hair (stylized). Filed from the D0 render at this inspection (supersedes listing-level filing). **PASS (file-confirmed)** — proven bare with modeled anatomy; CC BY clean.
