# Eirie fishnet inner-thigh hole fix — 2026-12-15

User verdict that started this: inner thigh toward the knees had a hole
"like a boxing glove thumb whole hand... should be flush and connected...
keep sending me stuff broken." Follow-up direction: also apply the fixed
stockings to the glitch-sexy variant, leave that top exactly as is, save
both variants.

## What was actually wrong (root causes, found by measurement + by-eye)

1. The fitted 2K26 parts' local vertices sat in an offset space
   (`ws - off`, off ≈ (0.001, -0.023, 0.006)) while the body-hide mesh sat
   in live body space. The tights therefore rendered ~23mm behind where
   they were fitted — inside the front/inner thigh. That is the pink
   skin patches and the torn/disconnected fishnet.
2. The original Thea tights leg mesh itself had torn/missing faces on
   Eirie's much larger thighs (1,108 boundary edges before repair) and
   stretched verts, so re-projection alone could not make it connected.
3. The leg BVH face filter had holes in the front thigh, pulling verts
   around the side (fixed during diagnosis; superseded by shell below).

## Fix

- Fishnet legs rebuilt as a body-surface shell: Eirie's own morphed body
  faces (tpl_body_eirie=1), offset 8mm along smooth normals, z 0.58–1.07
  (boot rim to under the brief), cylindrical UV mapped into the original
  Thea tights texture's fishnet region, weights copied exact from the
  body verts. Result: flush, connected, no hole, follows the leg in walk.
- Brief kept exact original geometry (unshifted). Shell top tucks under
  the brief, closing the pink hip band seen in the first hybrid pass.
- Both variants got the same fixed stockings.
- Tops untouched: brassiere vertex hash before == after, asserted in
  `fix_fishnet.py`. Flush top `9613ff152ee8…`, glitch-sexy top
  `36af880a3d4a…` (the glitch-sexy top is exactly as the user approved).

## Saved templates

- `templates/eirie_2k26_thea_flush_default/` — DEFAULT flush fit.
  Fitted GLB 19,593,924 B, sha256 `bffb95b0…c45`; body-hide `03c4667c…887`.
- `templates/eirie_2k26_thea_glitch_sexy_variant/` — glitch-sexy variant,
  top exact, stockings fixed. Fitted GLB 19,594,028 B, sha256
  `5e25c8f8…0de`; body-hide `389bd941…3d9` (unchanged from variants lane).
- Each folder carries `TEMPLATE.json` with hashes and proof paths.

## Proof (inspected by eye before reporting)

- Legs closeup, flush: `captures/eirie-flush-legs-close.png` — fishnet
  flush and connected across both thighs including inner thigh to the
  boot rim, no boxing-glove hole, no pink patches.
- Legs closeup, glitch: `captures/eirie-glitch-legs-close.png` — same.
- Front, flush: `captures/eirie-flush-front.png`; front, glitch (top
  exactly as approved): `captures/eirie-glitch-front.png`.
- Walk video (flush, idle→walk→idle, 15s, 450 frames):
  `eirie-fishnet-fixed-walk.mp4`, sha256 `6049b310…ff9`. Mid-walk frame
  inspected: fishnet connected, feet grounded.
- Grounding gate PASS: 450 frames, idle_viol=0, walk_viol=0,
  stance sole 0.005m. Glitch verify stance 0.005 pass=true.

## Honest remaining notes

- The black side panel on her right hip is the original brief's own
  design panel, present in the source set, not a defect introduced here.
- Fishnet diamond scale is larger than the original Thea stocking
  (cylindrical UV over Eirie's thighs); it reads clean and connected.
  Tightening the repeat is a texture-UV tweak if the user wants it.
- Staged durably in `~/workspace/xxxsl-eirie-fishnet-fix/` only.
  No repo push from this lane; parent lands/wires under standing go-ahead
  (register both templates, replace spawn copies).
