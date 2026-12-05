# Tool sources

## Vendored

### Wiggle 2 (wiggle_2_ultimate.py) — GPL-3.0
- Source: https://github.com/n30z3n/blender-wiggle-bones-v3 (v3.2.0)
- What: per-bone spring physics ("jiggle bones") for Blender armatures.
  Enable per bone (head/tail), tune stiffness/damping/gravity per bone.
- License: GPL-3.0 — vendored with license intact; derivative configs in
  `scripts/` are original work.
- Known issue: `bake()` has a Blender 4.0 API incompatibility (`channel_types`).
  Physics runs live on frame-change; bake needs a patch before game-engine export.

## Vendored

### blender-wiggle-2 rewrite — `wiggle2-rewrite/wiggle_2.py` — GPL-3.0
- Source: https://github.com/Labhatorian/blender-wiggle-2
- Why: full-bone collision (whole bone length, not just head/tail),
  per-bone collision objects, quality/iteration solver settings for ropes.
- Note: pick ONE wiggle addon — see `wiggle2-rewrite/README.md`.

### Bone Physics / Gravity Collider — `tools/bone-physics/` — GPL-3.0
- Source: https://github.com/MiniEval/Bone-Physics
- Why: gravity + collider workflow for hair/cloth bones; keeps jiggling
  bones from clipping through the body. Tutorial: search "Blender Gravity
  Collider Physics Workflow".

## Recommended (not vendored — install from source)

(none right now — everything worth having is vendored above)

## Blender built-ins used by the practice drills

- Cloth sim (Properties > Physics > Cloth) — capes, loose clothing.
- Soft Body (Properties > Physics > Soft Body) — flesh jiggle.
- Rigid Body (Properties > Physics > Rigid Body) — props, debris, ragdoll parts.
- Armature + IK + Spline IK — detailed bone/rig control underneath all physics.
