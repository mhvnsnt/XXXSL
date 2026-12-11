# XXXSL Genesis 9 build report — 2026-12-11

Base verified: IM00086958-01_Genesis9StarterEssentials1of3.zip
974,839,265 B, SHA-256 782625637f26eac1a9c046aadc2e0f24f17f99b1963a78b88fa0f466893e8440
exact, Genesis9.dsf inside. Extracted into ~/workspace/xxxsl-g9build/daz-lib
(merged with the 5 RenderHub packs + Yasmin G9 + 4 outfit packs).

## Built into game (models/)
- adya_g9.glb (Warloc Adya), gina_g9.glb (Hyxod HXD Gina),
  yasmin_g9.glb (VFoxGames Yasmin): Genesis 9 bare base 25,182 v,
  Base Feminine body+head and girl body+head morphs baked, eyes (2,120 v,
  Captivating Gaze Emerald), eyelashes (2,028 v, alpha cutout), mouth
  (5,079 v) delta-fitted to morphed head. Heights 1.692/1.693/1.71 m.
  Skin: Yasmin G9 set (Head/Body/Legs/Arms diffuse 2048 + normals 1024,
  UDIM tiles split to per-tile materials, UVs folded 0-1) because the
  base Feminine_01..04 skin sets live in Starter Essentials part 02,
  which is not held yet. Bald D0 (packs ship no hair).
- genesis9_morphlib.glb: Base Feminine baked, 168 live morph dials —
  Adya 2, Gina 2, Yasmin 2, Art Theory Body Morphs 158,
  Alternative Genders 4 (Alt Base BODY/HEAD, Alt Gender BODY/HEAD).
  Dial list: league/data/genesis9_dials.json. Proof capture with Adya
  dial at 1.0 inspected.
- Captivating Gaze: 13 iris colours; Emerald bound as default eye
  material on all G9 builds; scaled colour set in out/tex/gaze_*.jpg.

## Physics
l_pectoral/r_pectoral bones preserved in every GLB (export_def_bones
off, 154-bone G9 rig). league natural_motion.gd auto-hands pectoral
bones to Godot SpringBoneSimulator3D, so jiggle physics is wired by
bone name with no extra setup.

## Outfit pieces fitted (models/parts/, worn on Adya, captures inspected)
- g9-sexy-pleated-swimsuit (94,028 v, red pleated, fitted+textured)
- g9-trainee-shirt / jeans (shorts) / sneakers / suspenders
- g9-london-tanktop / pants / shoes
Fitting: Diffeomorphic MORPHED import + nearest-vertex morph-delta
transfer onto Adya shape; BaseColor textures bound from maker presets
(scaled 1024). Parts catalogue fitted_state updated.
- Kathy Tai Chi x2: materials only, zero geometry in zip; base outfit
  not held — cannot be worn until base geometry is pulled. Recorded
  honestly in parts catalogue.

## Registration
Roster OPEN free-agent entries Adya / Gina (HXD) / Yasmin (boss pick
for team), model manifests in models/manifests/*_g9.json.
Landing staged chunked (base64 pieces + manifest.json per big file,
reassembly hash-verified) at ~/workspace/xxxsl-g9build/landing/
with LANDING_MANIFEST.json. No repo push from this lane.

## Known gaps
- Starter Essentials part 02 (base skin sets, character skins) and
  part 03 (Toon) not held; skin currently Yasmin set on all three.
- No anatomical-elements geometry in part 01 (paid expansion);
  pelvis is smooth base. Anatomy upgrade still owed per league rule.
- Eye moisture shell alpha set 0 in GLB (was washing iris pale).
- Hair: none in packs; pixie dForce hair in base not exported
  (strand hair, needs card/mesh decision).
