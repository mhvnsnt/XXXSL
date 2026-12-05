# BlenRig 6 — source

- Source: https://github.com/jpbouza/BlenRig
- Vendored tag: `6_v4_0_1` (v4.0.1 — the Blender 4.x line; v4.0.0 was the first
  Blender 4 release. Main branch has moved to Blender 5.0+.)
- License: **GPL-3.0** (LICENSE vendored).
- What: full auto-rigging + skinning system for Blender. Biped (and quadruped)
  guide-based rig generation, pre-weighted meshes, corrective shape keys,
  and a **Mesh Deform cage workflow** (soft-body-ish deformation driven by a
  low-res cage — directly relevant to the soft-body deformation lab).
- Why it's here: it's the "generate a production rig in an afternoon" layer
  of the character pipeline — generate → rig → bind → deform → jiggle.
  Practice bodies from `examples/quaternius/` can be re-rigged with it, and
  its Mesh Deform cage is the cleanest way to get art-directable
  soft-body-style deformation without running a full sim.
- Verified: enables cleanly in Blender 4.0.2 headless
  (`blenrig` module, `enabled=True`). Not yet exercised end-to-end
  (guide → rig generation) in this repo — that's `practice/06-rigging-lab.md`.
- Install: Edit > Preferences > Add-ons > Install from Disk, pick the
  `addons/blenrig/` folder (or zip it first), enable "BlenRig 6".
