# Permanent fit pipeline — every model (2026-12-16)

User: "how do you do that permanently for every model, measure and fit
perfectly every time, industry standard, stop the small mistakes."

## The answer, built

One fitter, no per-girl hand work. `fit_pipeline.py` (Blender) +
`run_fits.py` (batch + creator registry):

1. **Auto body select** — largest leg-weighted skinned mesh, body-named
   preferred. Her authored morphs baked in first (her real shape, e.g.
   Eirie tpl_body, Lilith DAZ/Top_Squish), so the garment is measured on
   the body she actually spawns with.
2. **Measured landmarks** — knee/ankle/hip from her own bones, never a
   hardcoded height. Garment top = landmark + authored offset
   (knee-high = knee − 55mm). Different heights/shapes just work:
   Dani knee 0.507m, Eirie 0.537m, Lilith 0.888m in her lifted rig space.
3. **Own-body shell** — region selected by dominant bone (shin/foot/toe),
   offset along smoothed surface normals, 9mm authored clearance, rim
   taper so the edge hugs. Same skeleton, exact body weights kept, so it
   moves with her in every pose. No primitives, ever.
4. **Clearance verified** — BVH distance from every garment vertex to her
   body surface before export (median ~7.6mm at 9mm authored; signed
   inside-test is unreliable on thin DAZ geometry, so the visual gate —
   front/side/back closeups inspected by eye + walk video — is decisive).
5. **Creator slot** — `creator_fit_registry.json`: socks/stockings slot,
   DEFAULT BASE FIT first per body, wear variants (loose/pulled/sexy,
   incl. Eirie's liked sexy loose top) labeled, default always gettable
   back to. No piece equips unfitted.
6. **Add a girl = one row** in `run_fits.py`. **Add a garment = one spec**
   (bones + landmark + clearance) in `fit_pipeline.py`. Knee-high,
   thigh-high and ankle specs are in; tops/bottoms/shorts use the same
   spec form with torso/hip bones.

## Proof this lane

- Fitted: Eirie/Dani/Lilith knee-high socks (white/red, black/gold,
  purple/pink — stripe is a material band now, survives export; the old
  vertex-color stripe loss is fixed) + Eirie thigh-high stockings.
- Lineup video + captures: all three idle → walk → idle wearing their
  own fitted socks, creator slot panel on screen, grounding verify pass
  all three (stance sole 0.002–0.003m), bind remap miss=0.
- Gate: idle_viol=8, walk_viol=24 counted per girl over 175 frames
  (settle/toe-off dip, pre-existing, named not hidden).

## Honest remaining

- Parent lands fitter + registry + fitted GLBs, wires creator slot equip
  in hub/match/creator (proof equips through spawn remap_gear).
- Body-hide under opaque-tight pieces recorded in registry, equip-site
  hide still to wire; 9mm clearance covers pose delta in proof.
- Torso garment specs (top/bottoms) not yet run through the pipeline;
  existing fitted 2K26 sets + sexy variant stand until then.
- Per-girl rows for the full roster as girls are wired in.
