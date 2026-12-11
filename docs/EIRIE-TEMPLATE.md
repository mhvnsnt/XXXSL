# EIRIE TEMPLATE — the quality bar (saved Dec 11 2026, Jay's call)

Jay saw the pilot stills Dec 11 15:49 CST: "that's really good that actually
looks really high quality get that saved... save that quality and then if we
can get it higher quality we do that but this looks highest quality we can
get so far." This file is the exact recipe that made that quality. Every
Genesis 8 girl builds to this template. Written and ready, waiting to go in
(that safety check still stops the push). Local/private only — nothing
Batch A goes to Kaggle or any public service.

## The saved result (template face + body + hair)

- Game file: `eirie.glb` — 76,940,696 B — SHA-256
  `e0540880f0e1d8879343d19d1afc6df3d4bbda70aa52c259ef8574fbd8e1ac6a`
  (pieces ≤50 MB beside it put back together fingerprint-exact).
- Stills: `eirie-front.png` (789,375 B), `eirie-three-quarter.png`
  (781,397 B) — bright, textured, full body head to toe, blonde Toulouse
  Hair on, eyes/lashes present, A-pose (first showing).
- Height 1.825 m. Body 16,556 points, hair 35,228, eyelashes 464.
  One merged rig, 188 bones + 3 spring bones = 191; 170 joints exported
  (deform bones only). 3 meshes, 25 images embedded.
- TEMPLATE FACE = Head Morph dial at 1.0 (see below). Saved as-is;
  updated-face variants are separate files, default never overwritten.

## Exact build recipe

1. **Pack (whole, fingerprint-checked before use):**
   `eirie_kimotahla_for_genesis_8_female.zip` — 51,443,640 B — SHA-256
   `c1252a250be3a5fc39f7de108f7e050ef04480a15cb9738e1ecf65a863ea007c`
   (Eirie Kimotahla for Genesis 8 Female, GrimmSpring, RenderHub order
   #430601, $6.00, Extended Use). Extracted pack library at
   `batch-a/local-pilot/pack/My Library`.
2. **Core subset:** 727 whole Genesis 8 Female Starter Essentials files at
   exact `Content/...` paths, `batch-a/kaggle/core-subset/` (87,654,527 B,
   each size/CRC/fingerprint checked). Includes base figure
   `Genesis8Female.dsf`, Toulouse Hair, eyelashes, base morphs, base
   skin/eye pictures, hair pictures.
3. **Tools:** Blender 5.2.0 + Diffeomorphic `import_daz` 5.3.0 (installed
   in local Blender; version (5,3,0) confirmed in its `__init__.py`).
   Material method BSDF (plain Principled). Content dirs, in order:
   core subset `Content/`, then pack `My Library/`.
4. **Import:** Diffeomorphic easy import, `fitMeshes='MORPHED'`,
   merge rigs on, transfer hair/face on, of three files together:
   - `People/Genesis 8 Female/Characters/Grimmspring/Eirie Kimotahla/Eirie Kimotahla.duf`
   - `People/Genesis 8 Female/Hair/Toulouse Hair/Toulouse Hair.duf`
   - `People/Genesis 8 Female/Anatomy/Genesis 8 Female Eyelashes.duf`
   Then the add-on's own merge-rigs operator so hair/lash rigs merge into
   the character rig (one armature check).
5. **Morph dials (the face/body recipe):**
   - Eirie Kimotahla Body Morph — **1.0** (16,556 deltas, every body point)
   - Eirie Kimotahla Head Morph — **1.0** (6,106 deltas; THIS is the
     template face)
   - PHMEyelashesLengthUpper / Lower / Curl — 1.0 each (stock dials)
   - Nothing else dialed. Her shape is her own two sculpts, no dial stack.
   Morph shape keys built from the maker's .dsf delta tables where the
   importer did not carry them (DAZ cm x,y,z → Blender x,-z,y ×0.01),
   then baked at the dial values with a delta check (bake max move
   0.173 m). Face variants change ONLY the Head Morph dial (0.7 / 0.5,
   softening toward the base Genesis 8 Female face); Body stays 1.0.
6. **Hair (saved style + color):** Toulouse Hair (free, in core set;
   promo Cleo Hair is separate/paid — not bought). Saved color = blonde:
   cap diffuse `SW_Toulouse_01B.jpg` (1500×1500, golden blonde), strand
   diffuse `SW_Toulouse_01.jpg` (2500×2500, brown strands), bump
   `SW_Toulouse_BUM.jpg` (2500×2500), transparency `SW_Toulouse_TR1.jpg`
   (2000×2000) + `SW_ToulouseT_Base_TR.jpg` (1500×1500). Other color in
   hand: `SW_Toulouse_03B.jpg` (1500×1500, dark brown cap with pale
   mint-green tint highlights) — swap cap diffuse 01B→03B for dark hair.
   No other Toulouse colors are on this machine; more live in the full
   core zip / DAZ product, none bought.
7. **Skin (16 materials, DAZ Uber Iray → Principled BSDF):** her own
   diffuse maps — face/torso/legs/arms 4096×4096 PNG
   (`Eirie_Kimotahla_face_10.png`, `_torso_05`, `_legs`, `_arms`),
   eyesocket 2048×2048, mouth/teeth 2048×2048, iris/sclera 2000×2000.
   Bump = DAZ base maps (`G8FBase*MapB_100x`) at strength 1.5; glossy/
   top-coat from base specular maps, top-coat weight 0.4146154. No normal
   map, no subsurface scattering — the maker ships none; do not invent
   either. Skin tone changes cleanly by material base-color tint
   (multiply) on the skin surfaces — textures untouched, whole files
   only; tint variants are separate files.
8. **Spring bones + physics values:** added glute L/R (parent pelvis) +
   belly (parent abdomenLower) spring bones with region weights
   (317 / 332 / 428 points). Physics values: belly [0.9, 0.6, 1.0, 0.1],
   breast [1.4, 0.5, 0.8, 0.07], butt [1.1, 0.55, 0.9, 0.09]
   (stiffness, drag, gravity, radius).
9. **Stills:** Cycles CPU, 32 samples + denoise, 800×1200, world
   background (0.9, 0.9, 0.9) strength 1.2, one sun light rotated
   (50°, 0°, 30°), camera 4.3 m out at height 0.92 m, front + 35°
   three-quarter. Bright, textured, full body — never clay, never dark.
10. **Export:** Blender's own glTF exporter only
    (`bpy.ops.export_scene.gltf`, GLB, `export_morph=True`,
    `export_morph_normal=True`, `export_skins=True`,
    `export_def_bones=True`, `export_apply=False`), every shape key
    unmuted, hidden meshes unhidden. Read the GLB back: morph counts
    equal source (7 = 7; 14 raw targets, eyelash mesh repeats its 7
    across 2 primitives). No hand-written export surgery, ever.

## Could it go higher quality? (plain, no fake claims)

- **Already at source quality:** textures are the maker's full 4096² maps,
  unshrunk; geometry is the full base + hair + lash meshes. Nothing in
  the chain downscales anything.
- **Higher stills:** more Cycles samples / bigger resolution makes
  cleaner proof pictures, not a better model.
- **Skin realism:** maker ships no normal map and no subsurface
  scattering; adding either is new authoring, not a setting — only with
  Jay's call and done well.
- **Hair:** Toulouse is the free pick. Cleo Hair (her promo hair) is a
  separate paid product — not bought without Jay.
- **Face:** template face is Head Morph 1.0. Jay Dec 9: face reads a
  little too much like an old white lady; change only a little, only
  done well. Variants at 0.7 / 0.5 sit beside the template for his pick.
- **Alive quality:** stills prove build quality only. Clean counts only
  after in-game moving proof (no spaz/flop/twist) — movement top-10 plan
  bar. That proof is still owed for Eirie.

## Changeable, by design (Jay Dec 11 15:49)

- **Face:** Head Morph dial 0–1 (template 1.0; variants 0.7, 0.5).
- **Hair color:** cap diffuse swap (01B blonde saved / 03B dark in hand)
  or material tint; hairstyle saved above.
- **Skin color:** material base-color tint on skin surfaces, textures
  whole and untouched.
- Every change is a separate variant file. The template/default is
  never overwritten.

## CORRECTION — the saved new look is the headline (Dec 10, Jay's order)

The face/hair change Jay asked about Dec 11 was already done and saved
Dec 10 ~18:26 CST, commit `d1b2b34`: "Eirie new look: body kept, Nanami
face default, red Toulouse hair, blue iris, dramatic lashes; originals
saved as named template pieces" (+ `1caa8df` phenotype presets, skin-tone
testing, capture-proven). Jay saw it and told us to save it. The Head-dial
0.7/0.5 softening was the older Dec 9 plan; dial variants are extra
options only — the saved new look is the direction.

**New-look default (exactly as committed):**
- Body: Eirie kept (Body Morph 1.0, her skin).
- Face template default: **Nanami** (face strength full; sculpt offsets
  stay on top when templates change).
- Hair default: **red Toulouse** (same Toulouse style, red color).
- Iris default: **blue**. Lashes default: **dramatic**.
- Captures in repo: `review/signings2/eirie-newlook-front/face/left/
  right/back.png` + `eirie-original-face-selectable.png`; local copies
  `xxxsl-work/eirie-newlook-front.png` / `eirie-newlook-face.png`
  (looked at Dec 11: red hair, blue eyes, Nanami face on Eirie body,
  creator screen reads "Pilot ready: Eirie's body kept, Nanami face,
  red Toulouse hair, blue iris, dramatic lashes").
- Capture test: `builds/siren_league_game/tests/eirie_newlook_capture.gd`.

**Original pieces saved, selectable, never lost** (template-piece rule,
Jay Dec 10: anything swapped out is saved as a named selectable template
piece, always gettable-back-to, usable on other models; replacement
becomes default, original never lost). In repo
`builds/siren_league_game/league/data/template_pieces/`:
- `eirie_original_face.json` — original face (Head Morph 1.0 above),
  slot face_template, creator key `tpl_face_eirie`, usable on any
  Genesis 8 creator model.
- `eirie_original_hair.json` — original hair (Toulouse authored/blonde
  saved above), creator hair id `toulouse_authored`.
- `eirie_original_iris.json` — original iris, creator iris id `authored`.
- `eirie_original_lashes.json` — original natural lashes, creator
  lashes id `natural`.

**Changeable system already exists — build on it, no scratch:**
`builds/siren_league_game/league/creation/player_creator.gd` +
`league/data/player_creator.json` (template body/face, sculpt sliders,
part swaps, phenotype presets, skin-tone testing, save recipe). Skin
color and face changes go through that system; the tint/dial stills in
`eirie-variants/` are extra option pictures, not a second system.
