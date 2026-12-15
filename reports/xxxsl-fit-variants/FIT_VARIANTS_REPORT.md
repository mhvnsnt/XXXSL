# XXXSL fit variants system (2026-12-15)
Staged durably in ~/workspace/xxxsl-fit-variants/, NO repo push (parent lands).

## User rule implemented
Cup size does not matter; smallest bikini/underwear pieces from WWE 2K26
are fine as examples. What matters is fit: every clothing piece has a
DEFAULT BASE FIT, fitted correctly flush on that model's own body shape
at first selection and labeled as default. Different body shapes get
their own correct default. Wear variants (sexy glitch, loose, pulled)
are separate selectable labeled wears of the same piece; a variant look
is saved/labeled as it looks, never passed off as default, and the
default base fit is always gettable back to. Pulling all parts from the
whole game remains the bigger job; this system applies per piece.

## System
- Registry: fit_variants_registry.json (variants, per-body default
  labels + measured clearance, creator selection rule: piece tile ->
  FIT menu, DEFAULT BASE FIT first, then wear variants, recipe saves
  piece+variant per slot per girl).
- Code: godot-proof/fit_variants.gd. VARIANTS list with labels;
  apply_variant(mesh_instance, variant_id) vertex-transforms the actual
  fitted slot mesh in bind space (front +z), weights/skeleton untouched,
  no bones stripped, original mesh cached so default restores exactly.
  Skinning format flags preserved (surface_get_format passed through;
  without it variant meshes render buried/flattened, found by eye).
- Example pieces: actual extracted WWE 2K26 Thea Hail set (smallest
  top/bottom): brassiere + tights brief/fishnet on Dani/Eirie/Lilith,
  from xxxsl-2k26-tight-fit-v2 fitted GLBs (symlinked, not copied).
  Default clearance median: Dani brassiere 4.2mm/tights 4.0mm inside 0;
  Eirie 4.3/4.0 inside 3; Lilith 4.3/4.1 inside 0.
- Variants: default_base (identity, body-hide on, 2K method);
  sexy_glitch (bra slipped asymmetric drop 35mm/forward 20mm/tilt,
  brief drop 10mm; Eirie observed look, labeled not flush);
  loose (xz scale 1.06, drop 20mm, saggy);
  pulled (bra drop 60mm, waistband gradient drop up to 70mm,
  stockings stay on legs).
- Body rule found by eye: original body shown in variants clips/buries
  garment (unsquished vs body-hide); body-hide stays on for all
  variants, original body off. Skin revealed is body-hide skin.

## Proof (inspected by eye)
Godot 4.7.2 in-engine, shoot_variants.gd, banner label burned into
every picture/frame. Captures: lineup-{default_base,sexy_glitch,
loose,pulled}.png, eirie-{same}.png, lineup-default-return.png.
Video videos/fit-variants.mp4 (106 frames, 12fps, sha256 dcd2efbb):
default -> sexy glitch -> loose -> pulled -> default return + walk.
FIT_VARIANTS PASS. Grounding gate 310 frames: Dani/Eirie 0 violations;
Lilith walk_viol=8 this run (idle 0) - named, not hidden; v2 lineup
passed 450/0, check Lilith walk clip/arms-lane GLB on landing.

## Honest remaining
- Variant skin patches: body-hide footprint edges show as skin patches
  on Eirie thighs/arms in pulled/loose closeups. Next tier: per-variant
  body-hide footprint (hide only under variant garment position).
- Variants are static vertex wears, no cloth sim/gravity sag yet.
- Only brassiere+tights slots variant-transformed in proof; system is
  per-piece, extend registry as full CAS catalogue lands.
- Not spawn/creator-wired; parent lands + wires FIT menu into creator.
No repo push.
