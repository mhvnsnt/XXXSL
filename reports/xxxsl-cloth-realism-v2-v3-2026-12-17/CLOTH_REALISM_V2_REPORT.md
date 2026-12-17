# Cloth redo v2 — grab/lift/ball in hand + take off/ball whole (Dec 17)

User verdict on v1: barely noticeable, triangle tears. Ball-up clarified:
grab shirt, lift it, ball the lifted part up in hand; take shirt off and
ball it into a ball. Real fitted Eirie full-coverage cut only, no procedural
garments, body whole (no hide), grounded idle/walk (VERIFY foot_y=0.025).

## Why v1 failed (measured, not guessed)
- Displacement capped +-0.18m from rest + grab weight 0.05 + shape-memory
  0.10/substep made balling mathematically impossible.
- Jacobi projection divided corrections by vertex degree: solver ~6x too
  weak under load, strain p99 hit 2.8-3.0 (triangle tears).
- Self-collision radius 9mm vs 10mm stitch: local patch expansion explosion.
- Body collision from sparse body verts: false pushes (571/3613 verts).

## Industry stack wired (researched)
XPBD compliant constraints + small steps (Macklin et al. 2016; Small Steps
SCA 2019), graph-colored Gauss-Seidel constraint batches (Vellum/Marvelous
class), strain limiting projected last every substep (10 colored sweeps),
bending/shear separate compliance (swim knit high-stretch low-bend, never
denim-stiff), long-range attachment/shape memory only while worn, seam/
boundary tear points monitored vs material tear strain, self-collision
spatial hash with thickness + local-patch exclusion, exact morphed body-mesh
collision (229,538 dense surface samples, signed by normals), CCD via
substeps + per-substep displacement cap + garment-volume clamp, adaptive
remesh (midpoint subdivision, top stitch ~10mm) + fine weave shader.
Material library: 10 materials (swim_lycra, cotton_jersey, cotton_woven,
denim, satin, silk, leather, mesh_net, wool_knit, sticky_glue), each own
compliance/bend/shear/friction/tear strain/max strain/damping/thickness.
Grab = kinematic core patch only; sheet follows through constraints.

## Proof
videos/cloth-realism-v2-proof.mp4 (18.0s slow): rest, grab hem+lift+ball
in hand, squeeze, release snap, pull stretch, release, take top off over
head, ball whole top, squeeze hold, put back on, walk.
Captures captures/v2-*.png. Code code/cloth_xpbd_v2.py,
renderer godot-proof3/shoot.gd. No repo push (parent lands).

## Measured (cloth_v2_timeline.json)
- rest: top p99 strain 0.083, tear points over 0
- ball in hand: hem mean y 1.261 -> 1.384 (lifted+balled), p99 strain 0.57,
  seam max 0.57, tear points over 0 (tear limit 0.90)
- snap back: p99 0.051, hem back to 1.266
- pull stretch: p99 0.83, tear points over 0
- takeoff lift: strain ~0 (rigid lift off body), hem y 1.83
- ball whole: RMS radius to hand 0.075m, p99 strain 0.45 (at safety cap),
  tear points over 0
- redressed p99 0.047, walk p99 0.119, tear points over 0

## Honest defects, eye-checked
- Ball-in-hand: lifted cloth balls at the hand proxy but reads partly as a
  twisted sheet across the chest; hand is a sphere proxy, not a real hand.
- Pull stretch still stretches lycra hard (p99 strain 0.83, 520 edges over
  0.45 safety cap); no holes/tear points, but triangle stretch is visible.
- Bottom pull leaves a small detached-looking fragment on the thigh in the
  pull capture; bottom hem edges jagged at rest/walk.
- Stitch ~10mm top / ~15mm bottom, finer remesh still owed; CPU sim
  ~1s/frame, not realtime (GPU/graph-coloring port is the wiring step).
- Takeoff lift is clean but stiff (whole top rises as one piece over head).
Show with defects, user decides.
