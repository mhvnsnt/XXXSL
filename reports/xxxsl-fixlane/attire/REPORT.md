# XXXSL attire fix — Alexa & Bianca onto Dani Vega

Staged in `~/workspace/xxxsl-fixlane/attire/`. No repo push (per task).
Script: `fit_attire.py` (Blender 5.3.1, EEVEE, Principled/textured).
Diagnostics: `diagnose.py`, `diagnose2.py`, `diag_arm.py` + logs.

## Root causes of the prior render (plainly)

1. **Untextured look** — prior `render_proof.py` used
   `BLENDER_WORKBENCH` + shading `color_type='MATERIAL'`, which shows flat
   material colours and ignores image textures. The textures were always
   there (Alexa 14 images, Bianca 5, Dani 12). EEVEE + the imported
   Principled node trees shows them. (Hair materials `jm_hair_flat` are
   genuinely flat colour in the source — no hair texture exists to show.)
2. **Sleeves empty / arms outside** — three stacked errors:
   - Source arms are near-horizontal (shoulder→wrist ≈15° below horizontal);
     Dani's A-pose arms are ≈46° below horizontal. Needed correction ≈31°
     downward, per side.
   - The old pose rotated `J_Shoulder_L/R` by euler **Y** +1.15 rad (66°)
     on both sides. On this rig the shoulder bone's local Y axis is roughly
     vertical (bone X runs along the arm, Z points forward), so a Y rotation
     swings the sleeve *horizontally*, not down — and local Y points up on
     the left, down on the right, so the same value swung the two sleeves in
     opposite directions.
   - **Bianca's armature edit bones are flipped vertically about the hips**
     (head bone at z=0.398, feet at z=2.07, while her meshes sit upright at
     z=0–2.01 via the bind matrices). Posing her shoulder bones rotates
     sleeves around waist height with mirrored axes. Her skeleton cannot be
     posed like Alexa's at all.
3. **Clothing/hair too high** — uniform scale 0.96 was a guess. Measured:
   source head top 1.939 m, shoulder 1.552, neck 1.647, hips 1.087;
   Dani head top 1.786, shoulder 1.447, neck 1.537, pelvis ≈1.06.
   The proportions differ, not just the size: hips are nearly the same
   height on both, but the source torso+neck is ~10 cm longer. Any single
   scale that fits the feet puts shoulders/collar/hair ~4–10 cm too high,
   and one that fits the shoulders sinks the feet/hips.

## Fix method (measured, no guessing)

The source rigs are not posed. Evaluated garment geometry is refitted:

- **Z warp**: piecewise-linear through measured landmark pairs
  (feet 0→0.005, ankle .099→.086, knee .582→.507, hip joint 1.016→.961,
  pelvis 1.087→1.060, chest 1.421→1.354, shoulder 1.552→1.447,
  neck 1.647→1.537, head 1.776→1.615, head top 1.939→1.786).
- **Girth**: X scale and Y front/back affine per height from torso+leg
  cross-sections of Dani's body vs the source body (Alexa `M_Body`;
  Bianca ships no body/head mesh, but her garment heights match Alexa's
  skeleton to ~1 cm, so the same source profile is used for her).
- **Arms**: both source and Dani arms are essentially straight
  shoulder→wrist lines, so sleeves get one rigid rotation from the source
  arm direction (15°) to Dani's (46°), length scale 0.502/0.545 = 0.921,
  pivoting at Dani's shoulder joint, blended into the torso by the
  original arm vertex-group weights. Sleeve radius is *not* shrunk
  (Dani's arm flesh radius ≈ source sleeve radius; measured centroids
  also put Dani's arm flesh ~14 mm below her joint axis, so the sleeve
  centre is dropped by that much — first pass shrank sleeves to 0.90 and
  her upper arm poked through the underside).
- **Hair/piercings**: head-landmark transform (X/Y scaled to Dani's head,
  Z by the warp; long braid/pigtail tails pulled in to Dani's back).
  Bianca's duplicate `M_Hair_SC_NoBraids` scalp is hidden; the full
  braided `M_Hair` is kept. Source body/head/eyes/teeth (Alexa) hidden;
  Dani's own hair hidden when attire hair is on.
- **Weights**: transferred from Dani's body by nearest vertex (top-4,
  normalised), armature modifier bound to Dani's armature, so the
  exported fitted GLBs deform with Dani.
- **Render**: EEVEE (Blender 5.3 enum `BLENDER_EEVEE`), 16 TAA samples,
  raytracing/fast-GI off, proof textures capped at 2048 px *after* GLB
  export so exports keep full-res textures. This VM had no `libEGL.so.1`;
  installed `libegl1`+`libegl-mesa0` (apt) and rendered on llvmpipe
  software GL (`LIBGL_ALWAYS_SOFTWARE=1`), ~90 s/frame at 720×900.
  First attempt at default 64 TAA samples OOM-killed the VM.


## Results (inspected by eye, iterated 3 passes)

Captures in `captures/`: `dani-bare.png`, `dani-bare-face.png`, and for
each attire full / `-face` / `-torso` / `-sleeve` / `-back` crops.
All textured (jacket print, lace-up top, skirt + purple hem, star
sleeves, lips tights, boots), arms inside sleeves at Dani's A-pose
angle with cuffs at her wrists and hands out, hair at correct head
height (Alexa pigtails, Bianca bun + braid down her back), earrings at
her ears, boots/kneepads/tights on her legs, feet inside boots.

Pass-1 defects found by inspection and fixed: sleeve underside
poke-through (radius + centre-drop above); hair scalp gaps (hair
expanded to Dani head size + 16 mm scalp lift); Bianca's top sitting
above/shallower than Dani's bust (lowered 40 mm, cup front ×1.28 —
it now reads as a bra top under the cropped jacket); Bianca's tights
front panel behind Dani's pelvis (front ×1.20 above z=0.80).

Fitted exports (attire meshes + Dani armature, weights transferred,
full-res textures; no Dani body mesh inside):
- `dani_alexa_attire_fitted.glb` 3,437,444 B
  sha256 8dc6ae9a1111c2ba475c280ea423f695b32987d10d68660966ad36c0c36dfb9e
  11 meshes, 1 skin, 10 images
- `dani_bianca_attire_fitted.glb` 3,362,944 B
  sha256 0c34f40466f126748ad4ab2211d7bdd8e0bf965c0f8ace3e30c4e10603422024
  6 meshes, 1 skin, 5 images

## Caveats / not proven

- Rest-pose fit only. Nearest-vertex weight transfer is unproven under
  animation; pose-test before calling these game-ready (skirt, braid
  and jacket shoulders are the likely weak spots).
- Hair is flat colour in the source (`jm_hair_flat`, no texture);
  card coverage still shows small scalp gaps at some angles — the
  source heads had painted scalp under the cards, Dani's does not.
- Dani's eyes render washed-out white in EEVEE here (her eye/cornea
  materials + this lighting) — pre-existing, not an attire defect.
- Alexa skirt hem shows noisy alpha fringe; that is the source
  `bottoms_color` MASK texture at this resolution, not the refit.
- Bianca source profile borrowed from Alexa's body (same skeleton /
  garment heights); if a Bianca body mesh surfaces, re-derive it.
