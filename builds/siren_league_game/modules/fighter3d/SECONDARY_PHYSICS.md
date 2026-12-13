# Secondary Physics — every bone works (2026-12-05)

Boss's order: models carry far more bones than the animations use, and
every extra bone must WORK, driven by physics. This pass wires that up
as ONE unified system for league fighters.

## Inventory — what was already on the shelves

| System | Source | Used for |
|---|---|---|
| SpringBoneSimulator3D | Godot 4.7 built-in (the VRM spring-bone system) | soft-tissue springs (main pass + follower skeletons) |
| Verlet chain sim | RetargetBridge (ours, proven in the bridge bouts) | tail / hair / cloth chains on the body skeleton |
| Wiggle 2 recipe | Physics Playground (`physics-playground/INVENTORY.md`) | the stiff-base → loose-tip stiffness gradient, encoded per joint in each girl's physics profile |
| Bone Physics / Gravity Collider (Blender) | Physics Playground | the design reference for colliders; in Godot the same job is done by SpringBoneCollision spheres/planes |
| godot-active-ragdoll | vendored in `addons/` | knockdown ragdoll blend (RagdollBlend) — untouched, not part of this pass |
| Jolt | engine physics | fight bodies / stage — untouched |
| Bounded Buoyancy | `addons/` | swimming — untouched |

Hand-built here: only the glue — the unified pass, the per-model
profile generator, and the parameter plumbing. No new solver.

## What got wired

**Per-model physics profiles** — `modules/fighter3d/tools/gen_physics_profiles.py`
(stdlib only) reads each girl's retarget profile + her GLB and writes
`modules/fighter3d/data/retarget/physics/<id>.json`: every chain
(tail/hair/cloth) with its segment count, total length and mean segment
measured off her own rest skeleton, damping/gravity/shape derived from
that length, radius from her segment size; every soft chain (sway +
breast/butt/glute bones) with per-joint stiffness/drag/gravity on the
Wiggle 2 gradient (stiff base → loose tip) and radii from her segment
lengths. 24 profiles generated; the girls with real secondary rigs:
Esau 13 chains / 15 soft, Tifa 33 / 8, Mileena 13 / 9, Hsien-Ko 9 / 6,
Karlach 1 / 2, Lilith 1 / 4, Laura 0 / 2, Selene 0 / 2.

**The unified pass** — `modules/fighter3d/scripts/fighter/secondary_physics.gd`:
- One SpringBoneSimulator3D ("SecondarySprings") on the body skeleton
  driving EVERY soft bone the clips leave behind — sway-class bones
  and the rest-class breast/butt/glute bones that previously got
  nothing — one setting per bone, parameters from her physics
  profile. No bone cap (the old NaturalMotion BodySprings stopped at
  8 bones on one global preset; it is now built with springs off).
- Squish: floor plane + pelvis and chest collision spheres sized from
  her own bone distances, so soft tissue compresses against the body
  and the mat instead of clipping through.
- Split exports: a spring simulator inside each follower skeleton over
  its own chain-class bones (Esau's 35-bone hair armature is the
  standing case), parameters scaled by her chain numbers.

**Bridge changes** — chain parameters now merge per model: class
defaults ← her profile's class averages ← the individual chain's own
entry (Karlach's 1.46 m tail now drapes at shape 0.015 / damping 0.92
instead of the global tail preset). With the unified pass present the
bridge rest-follows sway bones instead of basis-springing them, so no
bone is driven by two springs at once.

## Proof

`videos/karlach_vs_esau_secondary_physics.mp4` — Karlach (tail chain +
pectoral soft bones) vs Esau (hair armature + boob/butt chains), Hard
AI, captured by `tests/secondary_physics_capture.gd`, with the numeric
defect pass (`tests/defect_pass.py` over the capture's bone-position
samples) run before assembly. See the commit message / delivery report
for the defect-pass numbers and the honest label.
