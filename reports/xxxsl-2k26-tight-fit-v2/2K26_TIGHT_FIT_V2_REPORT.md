# 2K26 tight-fit v2: defect fixes (2026-12-15)
Staged durably in ~/workspace/xxxsl-2k26-tight-fit-v2/, NO repo push (parent lands).
Same actual extracted WWE 2K26 Thea Hail set on Dani/Eirie/Lilith as v1
(brassiere, tights brief+fishnet, l/r wrist, shoes/boots). No hand-made
pieces, no design change, no bones stripped, own hair kept.

## Fixes, root causes measured
1. Dani pink/spiked face: Godot GLTF skins carry EMPTY bind names, so v1's
   name-remap was a no-op (338/338 BINDMISS in diag). Dani fitted/body_hide
   skins have 338 joints (9 hair bones inserted after head) vs original body
   skin 329, shifting every later bind +9 (lips/teeth/eyes landed on wrong
   bones). Fix in godot-proof/shoot_26.gd `_glb_joint_names`: read joint
   names from GLB JSON, remap ALL extra meshes' binds by name to the girl's
   skeleton. BINDREMAP miss=0 all girls. Face close-up clean by eye
   (captures/dani-26-face.png; diag-hideonly-face.png shows the old spike).
   PARENT WIRING MUST apply this same remap in spawn wiring, or Dani face
   breaks again.
2. Boot ski toe: v1 profile warp stretched authored 30.7cm foot depth to
   Dani 49.6cm / Eirie 59.6cm / Lilith 54.2cm. v2 keeps warp for shin/x/z,
   blends foot depth to authored length scaled by leg ratio/foot length,
   heel-anchored; boot shin pushed out to same-leg surface+12mm so it sits
   outside tights. Result depth: Dani 25.7cm, Eirie 35.4cm total (foot
   ~30cm, shin back included), Lilith 29.3cm. Toes normal by eye all three.
3. Eirie fishnet/brief tearing: three causes fixed. (a) Snap smoothing left
   568/4303 tights verts inside body; v2 hard-projects inside verts to
   surface+4mm, inside now 3/4303 (Dani/Lilith 0), median clearance 4.0mm.
   (b) Body-hide deleted skin under transparent fishnet, punching holes;
   v2 hides only under opaque parts (brassiere, shoes, brief region) plus
   feet inside boots. (c) Nearest-vert weights had pelvis/thigh cliffs at
   hip crease; v2 region+side-filtered weights, adjacency-smoothed.
   Brief waistband seated, fishnet covers hips/thighs by eye. Thea set CAN
   cover Eirie at tight 4mm; no substitute part needed. Chelsea tights
   (46.4cm wide vs Thea 46.8cm) would not help; Jeff Hardy bottoms are
   male long pants, design change, rejected.
4. Lilith (found while checking boot): fitted/body_hide rendered 0.27m low
   vs original skeleton (Lilith_RIG lift 0.3015 vs exported root 0.028):
   eyes/mouth floated above horns, boot feet sank under floor (truncated
   boots in v1). Fix: gear node lift +0.27 for Lilith extras in shoot_26.gd.
   Eyes seated, boot toes complete, wings attached, grounded. PARENT
   WIRING MUST apply same lift (or fix export offset) for Lilith.

## Measured clearance (signed distance to morphed body, mm)
- Dani: brassiere median 4.2 inside 0; tights 4.0 inside 0; wrist 5.0/5.1;
  shoes median 16.3 (boot shell).
- Eirie: brassiere 4.3 inside 0; tights 4.0 inside 3; wrist 5.2; shoes 15.4.
- Lilith: brassiere 4.3 inside 0; tights 4.1 inside 0; wrist 5.2/5.1;
  shoes 19.7.
Body-hide faces: Dani 4561/36162, Eirie 4519/32736, Lilith 4310/48666
(includes feet inside boots).

## Proof (inspected by eye)
Godot 4.7.2 in-engine, shoot_26.gd. VERIFY stance sole Dani 0.003 /
Lilith 0.003 / Eirie 0.004 pass. GATE 450 frames idle->walk->idle:
idle_viol=0 walk_viol=0 all three, GROUNDING_GATE PASS.
Video videos/2k26-tight-fit-v2-lineup.mp4 (15s, sha256 cd239407...);
start/walk-mid/end frames inspected (captures/video-*.jpg): walk holds,
boots follow feet, fishnet holds on Eirie, Dani face clean, Lilith eyes
seated. Captures: per-girl front/face/legs-close/torso-close/side,
lineup-26-idle/settle, Blender fronts. Note side shots are mis-framed
(camera hits neighbouring girl, pre-existing v1 framing), fronts are proof.

## Honest remaining defects (seen by eye)
- Brassiere cups small on all three (pre-existing): under/side bust peeks.
  Needs larger-cup actual 2K26 top from full CAS catalogue, not hand-made.
- Eirie: small skin patches on left thigh and bare inner thighs where
  fishnet still pokes/missing in idle pose; boot-top gold rim flares wide
  over thigh; fishnet ankle gap between boot shin and shoe.
- Dani/Lilith boot-top gold rim also flares slightly; Lilith tail hangs
  between legs (her own, pre-existing).
- No cloth sim; not spawn-wired. Parent lands + wires fitted GLBs +
  body_hide GLBs, bind-name remap, Lilith +0.27 gear lift.

## Files
- fit26_v2.py (Blender 5.3.1), fit-*-v2.log, godot.log, diag-*.log
- godot-proof/models/{dani,eirie,lilith}_2k26_thea_fitted.glb
  sha256 dani 119d3810, eirie 5442bdf9, lilith 58cfa226
- godot-proof/models/{dani,eirie,lilith}_body_hide.glb
  sha256 dani 9a22cd24, eirie 389bd941, lilith 634d164c
  (anim GLBs are symlinks to v1 models, not copies)
- godot-proof/shoot_26.gd (bind remap + Lilith lift) + grounding_law.gd
- captures/*.png, videos/2k26-tight-fit-v2-lineup.mp4
No repo push.
