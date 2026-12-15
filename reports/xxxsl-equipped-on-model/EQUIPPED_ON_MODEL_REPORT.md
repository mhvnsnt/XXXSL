# XXXSL equipped parts actually on model (2026-12-14)

User correction: creator said "equipped" but the part was not attached to
the model cleanly the way 2K26 code/files do it. Fixed in proof.

## How it works (2K method)
- Pilot Dani Vega, 338-joint skeleton, no bones stripped.
- Each part is a separate fitted mesh: morph-conformed to Dani's morphed
  body (fitting-redo lane, 0 verts >2mm inside) with skin weights
  transferred onto her own skeleton (clothing-quality HQ gear GLB).
- Clicking a part tile in the CAS panel toggles that mesh ON HER BODY
  (shared Skeleton3D), not a side preview. Same button removes it.
- Recolour swatches tint the worn piece's material live on the model.
- Rotate preview turns the model; Walk_Loop proves weights carry every
  piece with the body (bikini, shoulder pads, knee pads stay seated).

## Proof
- Godot 4.7.2 in-engine, `EQUIP_ON_MODEL PASS`, 420 frames, 14.0s video
  `videos/equip-on-model.mp4` SHA-256 afba32dd…07f1a.
- Captures inspected by eye: 01 bikini worn, pads off · 02 shoulder pads
  clicked on · 03 knee pads clicked on · 04 top recoloured darker red
  while worn · 05 rotate · 06 walking, all pieces worn · 07 shoulder
  pads removed · 08 back on.
- Code: `godot-proof/equip_on_model.gd` (models symlinked to fitting-redo
  Dani + clothing-quality HQ gear; parent lands/wires into creator).

## Honest gaps
- 4 slots proven on Dani only; creator catalogue wiring (355 parts,
  per-girl fitted GLBs) is parent landing work — pieces without a fitted
  GLB still cannot wear, never faked.
- Recolour is a tint over the red colourway, so hue shift is limited;
  no-colour base per piece owed for full 2K-style recolour.
- Fit defects from fitting redo remain visible (top band-like, bottom
  crotch tip, shoulder pads slab-white, knee pads speckled grey);
  2K fitting-method lane owns fit quality.
- Tile pictures are creator-thumbs renders of matching slot pieces, not
  renders of these exact gear meshes.
