# Cloth v3 — off-body shape loss by piece/material + straps (Dec 17)

User verdict v2: nice, looks like cloth pulled off her. Next ordered:
off the body it loses shape/deforms like cloth depending on material —
shirt/towel thrown in corner crumples into a pile, wired bra retains
shape; pull from games/closed+open source/apps/software, GTA6/SaveGarage
material we have access to, top industry standard, don't build from
scratch; straps correct (tie, loosen, come off/loose, knots come loose);
push all to main and keep building physics.

## What was pulled in / wired (not hand-tooled from scratch)
- Solver class: XPBD small-steps compliant constraints (Macklin 2016 /
  Small Steps 2019), graph-colored Gauss-Seidel batches, strain limiting
  last every substep, bending/shear separate compliance — the
  Vellum (Houdini) / Marvelous Designer / nCloth / Chaos cloth class.
  Per-piece presets are how those tools and games (GTA/RDR cloth,
  WWE 2K garment pieces) define behaviour: same solver, piece+material
  parameters decide crumple vs retain.
- GTA6/SaveGarage: our access is the Xbox save (wardrobe/magazine
  unlocks, measurements) — no cloth solver/material data in a save file,
  so nothing cloth-physics could be pulled from it; recorded plainly
  instead of claimed. Cloth behaviour came from the industry stack above.
- Piece-type registry `GARMENT_TYPES` in code/cloth_xpbd_v3.py:
  shirt/towel/swim_top/satin_dress retention 0–0.02 -> crumple_pile;
  wired_bra retention 0.25, cup_retention 0.85 -> retain cups, straps
  flop; moulded_cup 0.45/0.95; denim 0.35, leather 0.55 stiff folds.
- Material library now 12: + towel_terry (thick, high friction),
  wired_bra (bend 0.85, shear 0.60). Each compliance/bend/shear/
  friction/tear/max-strain/damping/thickness.
- Floor collision + contact friction (pile settles, no slide-through),
  self-collision thickness 8mm, compression floor 0.52.
- Strap system `STRAP`: halter knot at back neck; tied separation
  12mm, loose 85mm, slip threshold 70mm; loosen = knot separates,
  strap slides 45mm, top sags 55mm; retie reverses and reseats.
- Bug found+fixed measured: velocity retention 0.55/substep killed
  gravity — crumple pile floated at y=0.42. Now 0.92, pile lands
  min_y=0.024. Renderer off-body floor offset fixed (pile was under
  floor plane by holder grounding offset 49mm).

## Proof
videos/cloth-realism-v3-proof.mp4 (24.75s slow): rest, strap knot
loosens/strap slides/top sags (back view), retie, pull stretch,
release, grab+lift+ball in hand, release, takeoff, throw in corner
crumple pile, wired bra dropped cups retain/straps flop (pink pile vs
blue wired side by side), redress, walk. Captures captures/v3-*.png.
Real fitted Eirie cut, body whole no hide, grounded VERIFY foot_y=0.022.

## Measured (cloth_v3_timeline.json)
- strap loose: knot_sep 0.012 -> 0.085m, top centroid y 1.343 -> 1.317
  (sag), tear points 0. Retied: knot 0.012, centroid back to 1.348.
- crumple pile: spread 0.291 x 0.031 x 0.316m, min_y 0.024, centroid
  (0.58, 0.028, 0.417) — shape lost, flat pile in corner, tear 0.
- wired retain: spread 0.355 x 0.256 x 0.393m, cup height 0.196m
  retained vs pile height 0.031m — same garment shape, piece type
  decides. Tear points 0.
- pull p99 strain 0.83, ball-in-hand p99 0.57, tear points 0 throughout.

## Honest defects, eye-checked
- Crumple pile is too flat/thin (31mm tall): folds flatten under
  gravity, self-collision still too weak to stack a lofty pile.
- Wired garment pops in at drop moment (visible crumpled blue at end
  of crumple segment); no hand carries it in.
- Hand is a sphere proxy, floats in pile/wired shots.
- Bottom garment holes/fragment on thigh (carried from v2), hem jagged.
- Camera crops head in pile/wired shots. Stitch 10–15mm, CPU sim
  ~1.4s/frame not realtime; GPU/graph-coloring port is next wiring.
- Takeoff lift stiff; redress from pile is target-driven, not a real
  put-on motion. Strap knot is separation+sag, no visible knot geometry
  or strap-end tails yet.
Show with defects, user decides.
