# Blend Physics Playground

Pose, play, and practice Blender physics on your own `.blend` models.
Built for the Scarlett model in TeraBox, works with any rigged character.

## What's inside

- `addons/wiggle_2_ultimate.py` — Wiggle 2 jiggle-bone addon (spring physics per bone).
  Install once: Edit > Preferences > Add-ons > Install from Disk.
- `addons/SOURCE.md` — where every tool came from + newer alternatives.
- `scripts/setup_jiggle_bones.py` — run inside Blender: auto-configures jiggle
  physics on the selected bone chains (stiff base, loose tip).
- `scripts/build_demo_scene.py` — run headless to generate `scenes/demo_playground.blend`:
  a 5-bone chain with jiggle physics, ground plane, ready to press Play.
- `scenes/demo_playground.blend` — the generated demo (open it, hit Spacebar).
- `practice/` — guided drills: posing, jiggle-bone lab, cloth/soft-body/rigid-body.
- `terabox/` — notes on your TeraBox `.blend` files and how to link them in.
- `tools/bone-physics/` — Gravity Collider addon (vendored, GPL-3.0):
  cloth-based bone colliders so jiggling parts don't clip the body.
- `tools/FREE-SOURCES.md` — free rigs/models worth pulling (Blender Studio,
  Mixamo, Sketchfab) + pointers into your own teardown library.
- `docs/grey-area-sources.md` — leads on leaks/rips/game assets. Local disk
  only, never committed — keeps your GitHub account DMCA-safe.
- `examples/pantera-tail/` — your Pantera tail rig from western-heart: the
  reference implementation of the stiff-base → loose-tip recipe, with proof
  renders and video.

## Full Stack (four layers)

1. **Native addons** (`addons/`) — physics that lives inside Blender:
   Wiggle 2 (jiggle bones), Bone Physics (gravity colliders),
   **Ragdoll Kitten** (rigid-body ragdolls on armatures),
   **Molecular+** (particle solver). Sources + licenses in `addons/SOURCE.md`.
2. **External engines** (`tools/physics-engines/`) — PyBullet, MuJoCo,
   Pymunk: real solvers outside Blender for prototyping ragdolls and
   pre-baking sims. Headless demo scripts included, all verified.
3. **Practice bodies** (`examples/`) — Quaternius CC0 rigged characters
   (Warrior, Ranger, Rogue, Wizard, Cleric, Monk) for ragdoll/jiggle
   drills; Pantera tail rig as the stiff-base→loose-tip reference.
4. **Drills** (`practice/`) — guided labs: posing, jiggle bones,
   cloth/soft-body/rigid-body, and the new **04-ragdoll-lab**
   (Ragdoll Kitten + Quaternius body, drop → tune → bake → blend back).

## Character Pipeline (generate → rig → bind → deform → jiggle)

The full stack above handles physics. This layer handles the CHARACTER
the physics acts on:

1. **Generate** — `tools/character-gen/mb-lab/` (install script; parametric
   MB-Lab bodies) or `examples/quaternius/` (CC0 rigged characters).
2. **Rig** — Rigify (built-in), **BlenRig 6** (`addons/blenrig/`, GPL-3.0,
   verified in Blender 4.0.2), or Mixamo auto-rigger (free web).
   Drill: `practice/06-rigging-lab.md`.
3. **Bind** — Envelope vs Automatic Weights vs Voxel Heat Diffuse.
   Drill: `practice/05-binding-lab.md`.
4. **Deform** — Corrective Smooth, Mesh Deform cages, shape keys + drivers,
   real Soft Body sim. Drill: `practice/07-softbody-deformation-lab.md`.
5. **Jiggle** — Wiggle 2 (`practice/02-jiggle-bone-lab.md`) or VRM
   **spring bones** (`addons/vrm-addon/`, MIT, verified in Blender 4.0.2)
   for portable hair/cloth/tail jiggle that round-trips to game engines.

## 60-second start

1. Install the Wiggle 2 addon from `addons/`, enable it.
2. Open `scenes/demo_playground.blend`, press Play. The chain should swing
   with spring physics — stiff at the base, loose at the tip.
3. Open your model (see `terabox/Scarlett.md`), select its armature, run
   `scripts/setup_jiggle_bones.py` from Blender's Text Editor.

## The jiggle recipe (works on tails, hair, chains, cloth bones)

1. Select armature > Pose Mode > select the bone chain root-to-tip.
2. Run `setup_jiggle_bones.py` (or set Wiggle Bone properties by hand):
   - Base bone: stiffness high, damping high (barely moves).
   - Ramp stiffness/damping DOWN toward the tip: amplitude grows, phase lags.
   - Tip bone: stiffness low, damping low (maximum swing).
3. Scrub the timeline. If the base swings the whole chain, the base bone's
   rotation is leaking — lock it (stiffness max) and re-test.
4. Collision: add a Collision object in the Wiggle panel to keep bones
   out of the body.

## Physics checklist (every practice session)

- Feet never below the ground plane.
- Facing matches movement direction (no crab-walking).
- No interpenetration: character-vs-character and bone-vs-body collision on.
- Hits visibly connect: impact frame + reaction, no whiffing through bodies.
- No T-pose/idle-looking characters during action beats.

## Sources

All third-party tools are documented in `addons/SOURCE.md` with their
licenses. This repo adds only original scripts and docs on top.
