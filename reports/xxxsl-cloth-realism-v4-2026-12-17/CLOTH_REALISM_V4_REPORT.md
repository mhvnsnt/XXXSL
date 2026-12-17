# Cloth v4 — pants shell collision + material physics + waistband compression (Dec 17)

User: likes v3; pants must stop clipping, shell good collision, legs/body
not through pants; pants same physics (take off, material texture/
consistency/thickness/crumple); pull industry standard, WWE 2K clothes
held, GTA6/SaveGarage clothes/files, GTA fit any piece any model,
waistband indentation in fat/stomach on vs none off; integrate theirs
into ours. Corrections: crumple pile fine as-is (thin cloth crumples
thin, pile thickness scales with cloth amount/thickness — not a defect);
no visible knot in v3 and this top may have no knot/ties — check actual
construction, knot system only on pieces that have them, don't invent
straps on strapless pieces.

## Construction checked from geometry
- Top (full-coverage fitted, 944v): halter neck loop continuous shell
  y1.45-1.53 x+-0.065, NO knot/ties/tails in geometry. v3 knot was
  invented — removed. Registry CONSTRUCTION has_ties=False; knot/tie
  system only for has_ties pieces with visible knot geometry/tails.
- Pants (full-coverage bottom, 976v): waistband+hip/leg shell
  y0.88-1.22, no ties. 2 detached 7-vert fragments (thigh bits).

## Pants clipping: root cause measured + fix
- Before: 82/976 pants verts inside body (signed), min -11.8mm;
  subdivided 287/3710 inside, min -9.7mm, median clearance 6.1mm.
- Fix: shell repair (fragment drop + distance-thickness projection to
  clearance, shrinkwrap-outside class), collision every substep with
  material thickness radius (denim 8mm), dense exact body samples incl
  legs (y0.25-1.70), CCD substeps+displacement cap, strain limiting.
- Honest: signed-inside count stays ~260/3710 because nearest-sample
  sign is unreliable in concave crotch/inner-thigh (nearest sample on
  opposite leg); distance-thickness constraint is the enforced one.
  Visually legs no longer poke through front shell; remaining skin
  patches are holes/jagged edges in the authored cut itself (see defects).

## Clothing system integration (GTA + WWE 2K -> ours)
- GTA component model: slot (lowr legs / jbib top) -> drawable mesh +
  texture/material variations + YLD cloth (sim mesh, pins, collision
  capsules). Ours: CLOTHING_SYSTEM registry, per-drawable material
  variants (denim/cotton/leather/swim), XPBD sim mesh, waistband/neck
  pins, exact body-mesh collision (superset of capsules).
- WWE 2K CAS: garment exact body skin weights + morph-coupled fit.
  Any piece any model: measured-shell regeneration from that model's
  surface + clearance (not uniform scale), same registry/materials.
- Held 2K parts inventoried (33 CAS parts incl Chelsea/Thea tights,
  Jeff bottoms in models/parts + CAS_PARTS_REGISTRY); GTA6 access is
  Xbox save/SaveGarage (wardrobe unlocks/measurements, no cloth solver
  or garment meshes in a save) — nothing claimed from it beyond the
  observed waistband behaviour, recorded plainly.

## Waistband soft-tissue compression
- Band radius 0.167m vs body waist 0.174m at y1.17-1.22: band worn
  stretched, pressure indents tissue by material elasticity:
  denim 10.4mm, cotton jersey 6.5mm, swim lycra 4.0mm.
- Rendered via body waist morphs (waist_sides/depth/belly) driven by
  sim indent track: on with pants, releases during takeoff, back on
  redress. Subtle at this camera; stronger localised dent + bulge
  above/below band is next.

## Material variants / piles (thickness scales with cloth)
- Denim pants pile 0.608x0.083x0.486m; cotton same shell
  0.631x0.079x0.496m — denim stiffer folds, slightly loftier; thin
  cloth crumpling thin is correct, not flattened-as-defect.
- Tear points over: 0 all phases. Pants p99 strain at denim-stretch
  cap 0.20 in walk (strain limiter working, no triangle tears).

## Proof
videos/cloth-realism-v4-proof.mp4 (21s): pants rest close, walk,
waistband indent side, takeoff (indent releases), denim pile, cotton
variant pile, redress, top pull (halter loop, no knot), walk.
Captures captures/v4-*.png. Body whole, grounded VERIFY foot_y=0.026.

## Honest defects, eye-checked
- Authored shell cut has holes/jagged hem edges: skin patches show at
  hip sides/front and top cups — cut repair/recut owed, collision
  cannot fix missing triangles.
- Waistband indentation subtle in render; morph-based, not localised
  dent+bulge yet.
- Top pull over-stretches (p99 strain 0.68, cups separate) — grab
  falloff too hard; halter loop itself holds.
- Sphere hand proxy floats; takeoff/redress target-driven; denim
  flat dark (no twill texture yet); stitch 10-15mm; CPU sim not
  realtime. Signed-inside metric concave-unreliable (above).
Show with defects, user decides. Board unchanged ~45%.
