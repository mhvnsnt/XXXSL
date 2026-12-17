# Cloth v5 — attachment + pants-down takeoff + anti-clip (Dec 17)

User verdict on v4, 4 problems: (1) pants still clipping, (2) takeoff
pulled pants straight through her instead of down and off, (3) top/hair/
pants floating in world space during walk/idle, clipping, not attached,
(4) fix all.

## Root cause (measured, not guessed)
v4 renderer fed sim WORLD positions into a skinned mesh (bones/weights
set): skinning transformed them a second time. Body animated, garments
double-transformed = floating near her, clipping. Sim also only swayed
garments in world space; no animated base layer.

## Fix: attached base layer + cloth on top
- Bone global poses dumped from Godot per sim frame (dump_poses.gd,
  holder space, idle/walk schedule, grounded holder_y=-0.039).
- Python skins garment base layer with exact body weights/morphs shell
  (skinning S=IBM@Pose verified 0.09cm median vs rest at idle).
- XPBD cloth sim shape/anchor targets = animated base; exact animated
  body-mesh collision (samples skinned per frame, normals rotated by
  dominant bone). Rendered UNSKINNED in holder space. Hair is skinned
  in body GLB and follows head (front/sides; back of head bald in this
  hair mesh/morph — defect below).
- Attachment measured: median sim-vs-base 3.3-4.8mm pants, 3.8-4.0mm
  top in idle/walk/redressed. No floating.

## Pants clipping
- Collision/repair push direction bug: pushed away from nearest sample
  point (inward when inside). Now push along body normal by signed
  distance. Shell repair: pants inside 394/3710 -> 1, top 212 -> 0.
- Recut check: boundary loops top [160], pants [171,7,7] — no
  topological holes to fill; v4 skin patches were clipping, not missing
  triangles. Boundary smoothing applied to jagged hem.
- Remaining: small jagged waistband edge, thin thigh fragment line,
  shin clip while pants bunch at knees. Signed-inside metric still
  sparse-sample unreliable in crotch/hips (125/3710 idle) — visual
  patches mostly gone vs v4.

## Takeoff: down and off
Waistband grab ring travels hips -> thighs -> knees -> ankles -> off
feet (11-18s), squeeze as ring passes knees/ankles, body collision ON
through takeoff, then pile. Top lifted up/off 20-24s. Redress pants up
legs + top on 24-28s (target-driven, named). Strain spike at thighs
phase (p99 1.30, tear points 38 that phase) — collision fighting grab
through hips; no visible triangle tears in captures, bunching at
knees/ankles reads as cloth.

## Waistband / material
Indent morphs stronger + belly bulge (dent at band, bulge above).
Denim twill diagonal shader, finer weave/stitch shader scale.

## Proof
videos/cloth-realism-v5-proof.mp4 (32.8s): idle front, walk, idle back,
pants down thighs, down ankles, pile, top off, redress, walk.
Captures captures/v5-*.png. Body whole, no hide. VERIFY foot_y=-0.012
(idle pose foot bone slightly under floor plane in render check).

## Honest defects, eye-checked
- Jagged waistband top edge + thin fragment line on thigh; shin clip
  during knee bunching; strain/tear spike mid pull-down (above).
- Hair: back of head bald (hair mesh/morph coverage), front/sides follow.
- Sphere hand proxy; redress/top-off target-driven; stitch 9.5-14mm
  mesh (shader finer); CPU sim ~1.2s/frame, not realtime.
- Waistband indentation still subtle in render.
Show with defects, user decides. Board unchanged ~45%.
