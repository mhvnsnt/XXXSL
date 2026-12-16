# Ryusan / Megami / Kiriko fix — owner eye verdict 2026-12-15

## Ryusan — untextured, wrong colours FIXED
- Served `examples/ryusan/Ryusan.glb`: 0 embedded textures, blue/green material factors (the wrong colours owner saw).
- Source: western-heart release `smutbase6-fidelity-sources-20261106`, `ryusan-mina.blend` (33,814,160 B, sha256 bedbe14f…01a3e). Packed textures present.
- Exported from source blend (Mina/Hair/Horns/suit/jacket/boots/Fur, authored NipplesFlat=1): `ryusan-source.glb` 10,776,704 B sha256 aef83746…fab8.
- Correction to earlier label: source DOES come with an outfit — Mina hero suit (purple/teal), jacket fur collar, boots, horns, pink hair/skin, black sclera/yellow iris. Not base-body-default-nothing.
- Capture `ryusan-fixed.png` Godot full-body front, eye-checked: pink skin/hair, hero suit colours correct.

## Megami — squashed down short FIXED
- Most-recent final-combine-v2 (tattoos + afro). Capture build afro armature sat floating above head; previous reseat (-0.45) buried face in afro and framing read squashed/short.
- Fix: afro_master root translated -0.34 (capture copy only, source untouched), straight-hair/Full/Hair.001/goggles/scalp-cap/headband hidden, taller framing (cam 1.95x height). Body AABB height 1.77.
- `megami-capture-fixed.glb` 15,464,676 B sha256 129a661f…17d17 (derived from ep1 megami-test capture build; full 476-key source remains final-combine-v2 in western-heart release megami-model-pieces-20261126, sha256 f464e6d7…a9d).
- Capture `megami-fixed.png` eye-checked: afro seated on head, face visible, correct proportions/height, tattoos on arms, own outfit.

## Kiriko — missing tattoos FIXED
- Served textures plain skin, no tattoos. Source: `kiriko_bare.blend` (clouddog-storage ppw-work-bare-base-work-20261115, sha256 f2145fb7…4e, matches XXXSL binaries-pieces/kiriko-restored manifest) + `kiriko-bare-textures.zip`.
- Diagnosis: tattoos are DAZ LIE multiply overlays in material node groups (Torso/Arms/Legs), dropped by glTF export. Overlay files: Side-Tattoo, Chest-Blacked, Neck-Breeder, Left Breast-Spades, Torso-Tribal, Pubic-Arrows, Ass-QoS/White-Black, MTT QoS, Arm floral/band/fist, Left Leg-Band, R Thigh-Tribal.
- Fix: overlays multiply-composited onto served diffuse maps exactly as LIE node groups do, images replaced in GLB: `kiriko-tattooed.glb` 28,691,468 B sha256 b4acdfc9…725.
- Capture `kiriko-fixed.png` eye-checked full-body: thigh tribal, leg band, breast spades, neck, side, arm tattoos all visible.

## Tobi (child lane, same fix round)
- Male Penis/Bulge meshes+keys deleted, female authored keys kept, eyes rewired (red/orange irises), body texture restored from western-heart intake, mask modifiers baked so hero suit covers. One outfit only (hero set separate pieces). Pictures/report in `../tobi-fix/`. Not yet landed (clone flag + quota); GLBs ready.

Board unchanged ~45% / models ~4%.
