# Full-body casting captures, 2026-12-15

Fresh Godot in-engine captures (720x1080, front, head to feet, grounded), script
`siren_league_game/shoot_casting_fullbody.gd`. No Blender substitutes, no hand-tooled clothes.

## Provenance verdicts
- Frieren top-right face picture: owner is right. `frieren-clothed-face.png` is byte-identical
  (md5 f52623103c33113f310bfd9ee075ad69) to `xxxsl-review/candidate-pack/mythics/frieren.png`,
  a 1920x1080 candidate-pack source image, NOT an in-engine render.
- Dani Vega top-left face picture: byte-identical (md5 68296d500e5882a769cb16b89a8da8ac) to
  `dani-vega-crop-face.png` from Godot script `shoot_dani_vega.gd` (Dec 11). It is in-engine,
  a bare-default close crop on flat background, which is why it read as a plain image.

## Outfit source per girl
- Dani Vega: own pack top/shorts/shoes/earrings (`dani_vega_attires.glb`), bandana hidden.
- Eirie: no own-pack outfit; actual WWE 2K Alexa attire fitted per body
  (`eirie_2k_alexa_fitted.glb`).
- Frieren: own pack mage dress/shirt/boots/earrings (`frieren_attires.glb`).
- Lucia (Sk1p): own pack top/shorts/shoes/earrings (`lucia_sk1p_attires.glb`), bandana hidden.
- Mandy: own pack cropped tank/jeans shorts/flip-flops (`mandy_attires.glb`).
- Mei: own pack default parka outfit/boots/gloves/belts (`mei_attires.glb`).

## Defects seen by eye (not clean, fix owed)
- Attire GLB exports carry no embedded textures: Dani/Lucia/Frieren/Mei clothes render white,
  Mandy grey. Bodies/hair textured correctly.
- Eirie 2K Alexa attire renders inflated/bloated around torso and skirt in bind pose;
  fitting/pose mismatch, not presentation-clean.
- Dani and Lucia share the same base body/outfit look; Lucia skin reads speckled.
- Mandy small in frame (deep AABB), eyes pale. Mei eyes white/rolled, parka untextured.
- Frieren dress/boots white, hair/face correct, grounded.

Board unchanged: XXXSL overall ~45%, models in game ~4%.
