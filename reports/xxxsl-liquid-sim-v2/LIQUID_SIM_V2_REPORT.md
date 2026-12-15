# XXXSL Liquid Simulation V2 — better-than-reference tier (2026-12-15)

Staged durably in `~/workspace/xxxsl-liquid-sim-v2/`, no repo push.
Reference: Sakura Rabbit stocking-tear/liquid video (paid Unity project,
not bought); this is our own build, upgraded past V1 on every axis the
user named: fluid solver, wetness shader, skinned stocking tear,
merge/trails/pool, closeups, grounded.

## Built (Godot 4.7.2 in-engine, Dani pilot, grounding offset -0.030)
- **Fluid solver**: drops substepped 3x with gravity vs viscous drag per
  type (water fast/thin, red medium, lotion slow/thick stick-slip),
  surface-tension cohesion between nearby drops, volume-adding merges
  on contact (19 merges in proof), teardrop stretch + wobble, meander.
- **Wetness field + shader**: per-leg 52x24 field (water/red/lotion
  channels), drops deposit, field diffuses and evaporates at per-type
  rates, rendered as a leg-conforming shell with a ripple/specular
  wetness shader. Trails are field-driven, not ribbon segments (V1 gap
  closed).
- **Pooling**: drops reaching the ankle splash beads and grow floor
  puddles (12 pooled in proof).
- **Stockings**: sheer garment mesh on BOTH legs, bone-weighted
  (thigh/shin/foot) CPU skinning refit to the live bone surface,
  fresnel sheer shader, top band, back seam. Tear shader: pinch pull
  displacement, hole discard, rim curl highlight, ladder runs.
  White glove tracks the pinch point. Tear 90%, hole stays, recoil
  spring. (GPU Skin bind route was tried first and seated offset on
  this rig; CPU skinning seats flush — named honestly.)
- **Reference framing**: pleated grey skirt with white hem stripe,
  seamless teal backdrop/floor, close leg camera, follow-drop zoom,
  compact bottom controls (Water/Red/Lotion/Burst/Pinch&Tear/Reset/
  Follow, keys 1/2/3/T/F).

## Proof
`LIQUID_V2 PASS frames=376 drops=7 merges=19 pooled=12 tear=0.9`
- Video `videos/liquid-sim-v2.mp4` 12.5s 854x480 sha256 fa733662…
  water → red+lotion → follow → pinch/tear/recoil → burst/pool.
- Captures 01–06 inspected by eye: stockings seated on both legs,
  red/lotion trails on skin, glove pinch + tear hole visible, feet
  grounded, puddle under foot.

## Honest gaps
- Drops still read as glossy pills in stills (better in motion);
  metaball surface rendering is the next tier.
- Wetness shell is front-arc only; full-wrap field is next.
- Capture is fixed-step 30fps on llvmpipe; GPU run is real-rate check.
- Not spawn-wired into hub/match; parent lands + wires.
