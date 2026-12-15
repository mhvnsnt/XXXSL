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

## Fix pass 2026-12-15 (textured clothes, identity audit)
White/grey clothes explained: house attire GLB exports carried NO embedded
textures (images=0), so Godot rendered flat base colour. Fixed by re-export /
texture injection from each girl's OWN pack (no hand-tooled clothes), original
textures first; recolor/retexture-ready for the show later. Fixed GLBs in
fixed-attires/ (dani 28 imgs, frieren 10, mei 31, lucia_sk1p 27, mandy 49,
lucia_hobossy 38). Eirie: Alexa bloating root cause was fit script setting
every tpl_* morph to 1.0; refit at authored weights (tpl_body_eirie +
tpl_face_nanami), actual 2K Alexa parts; proven Thea flush GLB also staged.
Mei eyes: Godot renames Eye.L->Eye_L so hide list missed untextured overlay
eyes; fixed. Lucia Sk1p speckle: DAZ bump maps attached as normalTexture;
stripped in lucia_sk1p_body_fixed.glb. Mandy small-in-frame: blend-shape AABB
extremes, framing capped; pale eyes body-side cornea/iris, still visible.

IDENTITY: owner right. Dani Vega IS Lucia (Sk1p): body vertex buffer
byte-identical, same 119 morphs, Face-C/Torso-C/Legs-C/Arms-C/Eye-1 textures
byte-identical; Dani source pack contains Lucia_gta6.blend renamed. No
distinct Dani in hand; true Dani needs a new pull. Sheet now shows Dani
labelled (=Lucia Sk1p base) and distinct Lucia (hobossy, Ashley_Williams
base, own-pack tank/shorts/sneakers textured). Other identities verified by
mesh/material/source: Eirie CreatorPilot+Alexa, Frieren Frieren 240116,
Mandy Ashley_Williams v4, Mei Genesis8Female parka set.

Remaining defects by eye: Eirie skirt still wide, shoes not covering feet;
Lucia hobossy hair over face, feet float slightly in frame; Mandy top white,
one pink sandal, eyes pale; Frieren dress plain white authored (gold trim/
boots textured). Board unchanged ~45% / models ~4%.
