# Eirie build record — 2026-12-10 (Genesis 8 build pass, lane 1)

Eirie Kimotahla is BUILT and in the game. This is the first Genesis 8 girl
through the full DAZ → Blender → Godot chain on this machine.

## Inputs
- Genesis 8 Female Starter Essentials core `IM00042071-01` extracted into the
  build library (`Genesis8Female.dsf` verified inside, 3,611,309 B).
- Her pack from the repo (commit `757cdf4`, SHA-256 verified on reassembly).

## Chain (all fixes are in the durable scripts in the build folder)
1. `build_eirie.py` — Diffeomorphic 5.3.0 easy import. Two script bugs fixed:
   - Diffeomorphic 5.3 MultiFile operators ignore the plain `filepath=`
     kwarg; the file must be passed as `directory=` + `files=[{"name": …}]`.
   - The default mesh fitting (`DBZFILE`) demands a DAZ Studio .dbz export;
     the direct-.duf route is `fitMeshes='MORPHED'`.
   - A leftover `bound_box` line crashed on Blender 5.3 property arrays;
     removed (the world-space corner code below it was already correct).
2. Morphs: Diffeomorphic's baked-morph loader does NOT build this pack's two
   morphs on a direct .duf import (import returns the base shape, no shape
   keys). The build therefore creates the shape keys directly from the
   maker's .dsf delta tables using Diffeomorphic's own conversion
   (`buildMorph`: DAZ (x,y,z) cm → Blender (x,−z,y) × 0.01). Both keys at 1.0.
   Evaluated height 1.826 m.
3. `fix_materials.py` — Diffeomorphic's BSDF mode still emits DAZ group
   nodes with no top-level Principled, so the first GLB carried **0 images**.
   Every material was rebuilt as a plain Principled graph with the maker's
   textures (her diffuse maps; DAZ base bump maps per teardown §10; cornea /
   eye-moisture as low-alpha glossy). Re-export: 15 images embedded.
4. `bake_morphs.py` — the Khronos exporter wrote no morph weights, so
   engines would show the base shape. Her morphs are baked into the game
   GLB geometry at 1.0 (the dials stay in the DAZ/customization layer).
   Two bake traps found and fixed: measuring later morphs against a basis
   already mutated by earlier ones, and the RNA `shape_key_remove` path
   rebasing the mesh when Basis is removed first (operator removal with the
   object active is the safe route). **Post-bake verification inside the
   script: mean vertex delta vs base 0.0395 m, max 0.1778 m — matches the
   .dsf delta tables (mean 0.0401 / max 0.1778).** 167 vertex groups intact.

## Outputs
- D0 render (Cycles): `review/signings2/d0-eirie.png` — her shape, her skin
  (4K maps, painted mottling visible), bald (her true D0: the pack ships no
  hair).
- Game GLB: `binaries-pieces/binaries-pieces/eirie-glb/` (56,021,736 B,
  SHA-256 `e1814c9d…cef2b`), also copied into the local project at
  `models/eirie.glb` and registered in `shoot_d0.gd`.
- In-game capture (Godot 4.7.2): `review/signings2/ingame-d0-eirie.png` —
  D0 SHOT err=0, h=1.83, textured and correctly shaped in engine.

## Still owed for Eirie (named, not hidden)
- **Physics wiring** (teardown §13 spec: Jolt + spring chains scaled to her
  mass class, additive glute/belly bones) and the motion contact sheet —
  not done in this pass; the additive-bone build is the next Eirie job.
- Eyelash geometry: the pack ships lash *dials* only; no lash mesh was
  imported. A G8F eyelash wearable conform is the fix when hair/lashes are
  assigned.
- ERC formula outputs (1,020 per morph) not applied; static D0 shape is
  delta-exact, posed deformation relies on the standard G8F rig.
