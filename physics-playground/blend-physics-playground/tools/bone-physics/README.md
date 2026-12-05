# Gravity Collider Bone Physics (vendored)

**Source:** https://github.com/MiniEval/Bone-Physics — **License:** GPL-3.0 (see LICENSE)

**What:** Blender addon that automates cloth-based bone collider setups.
Pick bones, and it builds the cloth sim + colliders so hair, chains, and
loose parts collide with the body instead of clipping through it.
Lives in the 3D Viewport Toolshelf under "Bone Physics".

**Install:** Edit > Preferences > Add-ons > Install from Disk > pick the
`bone-physics` folder (the `__init__.py` registers it).

**When to use it vs Wiggle 2:**
- Wiggle 2 = spring lag on the bones themselves (tails, braids).
- Gravity Collider = the collision side: keeps those jiggling bones (or
  cloth) from passing through the body mesh.

**Drill:** after Drill 02 (jiggle-bone lab), run this on the same chain and
watch the tip drape over a collider sphere instead of sinking through it.
