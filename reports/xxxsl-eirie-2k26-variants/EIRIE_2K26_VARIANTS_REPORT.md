# Eirie 2K26 variants: glitch-sexy template + flush fully-on (2026-12-15)
Staged durably in ~/workspace/xxxsl-eirie-2k26-variants/, NO repo push (parent lands).
User verdict on v2 Eirie: bra-top glitch is a sexy option, not fully on,
save/label as it looks (not flush like Dani's); bottoms clipping through
stockings. Both variants now exist side by side, selectable.

## 1. GLITCH SEXY variant template (saved exactly as looks)
- templates/eirie-thea-glitch-sexy/TEMPLATE.json
  id eirie_2k26_thea_glitch_sexy_variant, label "bra top not fully on":
  cups high, band above bust apex, lower bust exposed.
- GLBs byte-identical to tight-fit v2 (sha256 verified):
  fitted 5442bdf9..., body_hide 389bd941...
- Fresh Godot capture from the template files confirms the look unchanged
  (captures/eirie-glitch-front.png, VERIFY stance 0.002 pass).

## 2. FLUSH fully-on variant (new fit, fit_flush.py from fit26_v2.py)
- Same actual extracted WWE 2K26 Thea Hail set, no hand-made pieces.
- Brassiere cup extended downward (tapered to straps, +9.5cm at band)
  and snapped to torso-only BVH at 8mm: median clearance 8.2mm,
  inside verts 0. Bust fully covered, band under bust, flush by eye
  (captures/eirie-flush-torso-close.png). Tiny side speck remains.
- Bottoms/stocking clipping: inner-thigh extra clearance (+6mm),
  cross-leg bridging faces deleted, double-sided tights/brassiere.
  Tights median clearance 4.4mm, inside 8/4303. Small skin patches
  on thighs mostly gone vs v2; ONE inner-left-thigh fishnet hole in
  idle pose remains (geometry pulled away, not clearance: subdiv,
  same-leg snap, leg-only weights and 7.5mm all tried, each worse).
  Named honestly, next tier is per-pose corrective / larger tights part.
- Body-hide recomputed (4516 faces), bind remap miss=0.
- GLBs: godot-proof/models/eirie_2k26_thea_fitted_flush.glb
  sha256 5c45f425..., eirie_body_hide_flush.glb sha256 03c4667c...

## Proof (inspected by eye)
Godot 4.7.2 in-engine, shoot_variants.gd (VARIANT=glitch|flush).
Flush: VERIFY stance 0.003 pass; GATE 450 frames idle->walk->idle
idle_viol=0 walk_viol=0, GROUNDING_GATE PASS.
Video videos/eirie-2k26-flush-walk.mp4 (15s, sha256 e0a8ea8e...),
walk-mid frame inspected: grounded, top stays on, fishnet holds.
Captures: eirie-glitch-{front,torso-close,legs-close,face,side},
eirie-flush-{front,torso-close,legs-close,face,side,settle},
eirie-glitch-sexy-* (v2 originals).

## Wiring notes for parent
- Register both as selectable attire variants for Eirie; glitch-sexy is
  a deliberate look, never "fix" it into flush.
- Bind-name remap required in spawn wiring; grounding law gate applies.
- Not spawn-wired yet. No repo push from this lane.
