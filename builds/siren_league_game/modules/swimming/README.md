# Swimming module — Bounded Buoyancy wired in

The league's swimming mode water layer is **Bounded Buoyancy**
(github.com/NPARKYN84/bounded-buoyancy, MIT), vendored whole as a Godot
addon:

- `addons/bounded_buoyancy/` — the full upstream addon (42 scripts: body,
  water, layers, wind, compartments, foils, thrusters, cannons, fishing,
  2D variants) plus its demo scenes, `plugin.cfg`, and the upstream LICENSE
  (also copied as `UPSTREAM_LICENSE`).
- `addons/bounded_buoyancy_native/` — the optional native kernel addon
  (prebuilt Linux/Windows binaries from the same repo). The GDScript path
  works without it; the kernel is the fast path for hundreds of bodies.

Why this one: its trick is putting the submerged part's added mass into the
body's inertia every physics step, so light bodies stop rocketing out of
the water — swimmers float at the right depth, tilt, and right themselves.
It is Godot 4 native (GDScript), the same engine as this project, and the
2026-12-04 sweep proved it boots standalone in Godot 4.7.

## Proof

`swim_test.tscn` (this folder) builds three `BoundedBuoyancyBody` spheres
over a `water_level = 0` plane and steps real physics for 6 s: a
half-density body dropped from 3 m settles at the surface, a light body
rises from 3 m under, a dense body sinks. Run:

```
godot --headless --path . res://modules/swimming/swim_test.tscn
```

The vendored demo scenes (`addons/bounded_buoyancy/demo/demo.tscn`,
`demo_waves.tscn`, …) are also load-checked by `tests/load_test.gd`.

## What is still BUILD (not part of this wiring)

Buoyancy is the water, not the swimming: stroke animation (from the mocap
shelf, retargeted onto the UAL bone standard — see
`league/ANIMATION_MAPPING.md`), per-limb drag, and race rules are league
build work on top of this layer. In the FiveM host the same math gets
re-implemented in Lua against GTA natives, not ported literally (per the
source repo's own CODE_NOTES).
