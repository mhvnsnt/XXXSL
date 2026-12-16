# Qhala variants — source check 2026-12-15

Source: Qhala_Upgrade_Version_1.1.blend, SmutBase AnnoAD upgrade, CC BY-NC-SA 4.0,
pulled from mhvnsnt/physics-playground-pwa release model-intake-20261108 (117,072,476 B).
Inspected in Blender 5.3.1 directly.

## Skins / skin colors / textures
- ONE skin only. Materials: qhala_body_B_tenth, qhala_head_B_tenth, qhala_mouth_B_tenth,
  qhala_nails, socket_inner, brows/lashes Material, Tiny Iris/Sclera (Cat Default Constrict).
- 14 packed images: body/head/mouth BaseColor+Normal+glow+glowTrim (4K), head eyemask,
  nails, garden HDR. No alternate skin-color texture set in source.
- Glow trim is built in (body_glowTrim/head_glowTrim) — glow look is hers, no extra skin needed.
- Recolor route for show: hue-shift the B_tenth base maps / trim emission per episode,
  original kept as default. That is retexture, not a source skin.

## Outfits
- None. No clothing meshes in source. 8 character meshes only: body, head, tongue,
  TinyEye, brows, lashes, hand claws, feet claws. Suit look is body texture.
- Base body default, source comes with no outfit. Show dressing: actual WWE 2K parts
  fitted per body if owner wants her dressed, or her own glow-trim body as costume.

## Faces / eyes (all source keys)
- 136 shape keys total across body 35, head 37, lashes 40, brows 7, eyes 15, feet claws 2.
- Pupil shapes: Cat, Goat, Heart, Oval, Reptile, Square + Pupil Size.
- Iris: Grow, Shrink, Oval, Square, Convex, Cornea Bulge.
- Expressions: smile, smile open, grin, frown, mouth angry/wavy/raise/narrow/cat,
  lips part, pucker, cheeks puff, fangs large, eyebrow up/down/sad/angry, blink,
  lids sad/angry, nostril enlarge, boop.
- Body: thicc, belly size, waist slim, abs/ab def, hips/thighs/arms/legs/butt big,
  tail thickness, boobs variants, pregnant.

## Use in show
- Cobra-girl serpentine, tail chain physics, hood, fangs, tongue, claws.
- Prophet/omen role fits: pupil shape changes per mood (heart = lying/smitten,
  reptile = threat), glow trim pulses, tail never still.
- Authored life animation exists in complete GLB; idle/walk in served GLB.
