# XXXSL Liquid Simulation — proof report (2026-12-14)

Staged durably in `~/workspace/xxxsl-liquid-sim/`, no repo push.

## Built
Godot 4.7.2 in-engine proof on Dani (idle, grounding offset -0.030 applied),
camera on legs, sheer stocking on left leg.

- **Drops run down legs**: water / red / lotion ride the real leg surface
  (thigh/shin/foot bone centres + elliptical radius profile). Gravity vs
  viscous drag per type: water fast+thin, red medium, lotion slow+thick
  with stick-slip hesitation. Teardrop stretch by speed, meander,
  same-type drops merge and speed up.
- **Wet trails**: every drop leaves flattened glossy trail segments
  (interpolated between frames so trails are continuous), fading over 7s.
- **Stocking tear**: sheer tube mesh on left leg; pinch pulls fabric
  out+up (gaussian falloff), past threshold a real hole tears open
  (triangles removed, rim curls), release recoils on a damped spring,
  hole stays. Reset restores.
- **Controls**: Spawn Water/Red/Lotion buttons + keys 1/2/3, Burst x12,
  Pinch & Tear [T], Reset Stocking, Follow Drop toggle [F] (camera
  tracks newest drop), Viscosity + Drop Size sliders, Clear Trails,
  live drop/trail/tear status readout.

## Proof
`LIQUID_SIM PASS frames=91 drops=10 trails=504 tear=0.85`
- Video: `videos/liquid-sim.mp4` (11.2s, 960x540, sha256 c86c55f4…)
  water trails → red+lotion → follow drop → pinch pull → tear/recoil → burst.
- Captures 01–06 inspected by eye: trails continuous on both legs,
  stocking seated over left leg, tear hole visible, feet grounded.

## Honest gaps
- Trail segments are flattened glossy ribbons, not a fluid solver /
  wetness shader on skin; next tier is a skin wetness mask + normal ripple.
- Stocking is an elliptical tube fitted to bone centres, not a skinned
  garment mesh; pinch pull reads in video, subtle in stills.
- Capture ran ~8fps on llvmpipe (motion-interpolated to 24fps);
  interactive run on GPU is the real-rate check.
- Not spawn-wired into hub/match; parent lands + wires. Model GLB is a
  symlink to the lineup-idle copy, not duplicated.

## Files
- `godot-proof/liquid_sim.gd`, `main.tscn`, `project.godot`
- Run: `godot --path godot-proof` (interactive) or `-- --capture` (demo+video frames)
