# EIRIE TEARDOWN — finished (file in hand)

Boss's order (2026-12-08 11:39 CST): Eirie is "GTA 6 level detail"; document
EVERYTHING that comes in her file and how it was made, reverse-engineered,
because the league needs to be able to make models at that level one day.

## STATUS — LANDED

- **2026-12-08 ~23:20 CST: product archive in hand.** RenderHub download link
  went live (Order 430601, $6.00, paid via Shop Pay). Archive verified:
  `eirie_kimotahla_for_genesis_8_female.zip`, 51,443,640 bytes,
  SHA-256 `c1252a250be3a5fc39f7de108f7e050ef04480a15cb9738e1ecf65a863ea007c`,
  `unzip -t` clean, no errors.
- **Repo landing:** original zip split into 20,971,520-byte pieces + manifest at
  `binaries-pieces/binaries-pieces/eirie/` (doubled-prefix convention, live on
  origin/main); local second copy kept at
  `~/workspace/xxxsl-acquisition/eirie/eirie_kimotahla_for_genesis_8_female.zip`.
  Reassembly from the pieces reproduces the original SHA-256 exactly.
- **Inventory sheet:** `model-inventory/eirie-kimotahla.md` upgraded
  CANDIDATE → file-verified from this teardown.
- **D0: BLOCKED, honestly.** No Genesis 8 Female base figure
  (`Genesis8Female.dsf`) exists on this machine, and the Genesis 8 Starter
  Essentials download lane (browser task bca63bd0) has not landed it yet. Her
  morphs are deltas against base vertex indices and her materials reference
  base UV sets and base bump/specular maps, so no DAZ → Blender build is
  possible until the base lands. See §8. A D0 status sheet (vendor reference
  only, labelled NOT an in-engine capture) is at
  `~/workspace/xxxsl-review/signings2/ingame-d0-eirie-BLOCKED.png`.
- **Toolkit:** `~/workspace/xxxsl-wiring/eirie_teardown_tools.py` (validated on
  the Shinteo Urbosa G8F pack). Machine outputs in
  `~/workspace/xxxsl-acquisition/eirie/teardown-out/` (inventory.json,
  recipe.json, morphs.json, textures.json, materials_full.json,
  material_compact.txt, material_direct.txt, cellulite_analysis.txt,
  high-pass heatmaps + map crops).

## WHAT WAS ALREADY KNOWN (from listing research, EIRIE_FREE_CHECK.md)

- **Product:** Eirie Kimotahla for Genesis 8 Female, by **GrimmSpring**,
  RenderHub, **$6.00**, RenderHub **Extended Use** licence.
- **Class:** true BBW / fat-soft, marketed "massive 240 lbs," over-40 mature
  face, nude in her own promo.
- **Stated build:** ZBrush-sculpted head morph + body morph + her own skin,
  one-click load (a complete DAZ character preset, not a morph-only pack).
- **Maker context:** GrimmSpring specialises in large-female morphs and
  characters — Body Morphs 05 ($3), Gut Morphs ($4), Olivia Rawenna ($6,
  same price/class as Eirie). No free GrimmSpring items exist.
- **Licence caveat on file:** the DAZ Interactive Licence (§4) question
  applies to her as to every G8F girl in the league; not a point of
  difference. Teardown documents the asset; it does not settle licensing.

## 1. PACKAGE INVENTORY

Extracted to `~/workspace/xxxsl-acquisition/eirie/extracted/` (original zip
kept untouched). **33 files, 52,522,338 bytes uncompressed.** Full list with
SHA-256 (machine copy: `teardown-out/inventory.json`):

| Path (in archive) | Bytes | SHA-256 (first 16) |
|---|---|---|
| Instructions.txt | 1,947 | bbc21b55e6316e58… |
| My Library/People/Genesis 8 Female/Characters/Grimmspring/Eirie Kimotahla/Eirie Kimotahla.duf | 100,415 | ffeb74102690fc45… |
| …/Eirie Kimotahla Skin.duf | 150,255 | e7f5915c9af968ec… |
| …/Eirie Kimotahla Pose 01.duf | 18,206 | ef1e20bbbb0a9f1f… |
| …/Eirie Kimotahla Pose 02.duf | 18,785 | daad06289d41c0cd… |
| …/Eirie Kimotahla Pose 03.duf | 18,554 | fd40e0c6386fe77f… |
| …/Eirie Kimotahla.png | 205,786 | 01a37df6591954d… |
| …/Eirie Kimotahla Skin.png | 209,430 | 8dd832ba375d86b7… |
| …/Eirie Kimotahla Pose 01.png | 95,783 | 7518ff3a1c6b1d4… |
| …/Eirie Kimotahla Pose 02.png | 110,257 | 4fbe565d32c74ed0… |
| …/Eirie Kimotahla Pose 03.png | 110,082 | 98be05470cd16b57… |
| …/Characters/Grimmspring/Eirie Kimotahla.png | 205,786 | 01a37df6591954d… (identical file, duplicated) |
| …/Characters/Grimmspring.png | 12,633 | 97d7abd96ed677e2… |
| …/Poses/Grimmspring/Eirie Kimotahla Pose 01.duf | 18,206 | ef1e20bbbb0a9f1f… (identical, duplicated) |
| …/Poses/Grimmspring/Eirie Kimotahla Pose 02.duf | 18,785 | daad06289d41c0cd… (identical, duplicated) |
| …/Poses/Grimmspring/Eirie Kimotahla Pose 03.duf | 18,554 | fd40e0c6386fe77f… (identical, duplicated) |
| …/Poses/Grimmspring/Eirie Kimotahla Pose 01.png | 95,783 | 7518ff3a1c6b1d4… (identical, duplicated) |
| …/Poses/Grimmspring/Eirie Kimotahla Pose 02.png | 110,257 | 4fbe565d32c74ed0… (identical, duplicated) |
| …/Poses/Grimmspring/Eirie Kimotahla Pose 03.png | 110,082 | 98be05470cd16b57… (identical, duplicated) |
| …/Poses/Grimmspring.png | 12,633 | 97d7abd96ed677e2… (identical, duplicated) |
| My Library/Runtime/Textures/Grimmspring/Eirie Kimotahla/Eirie_Kimotahla_face_10.png | 12,369,437 | c22ce851738c0fed… |
| …/Eirie_Kimotahla_torso_05.png | 10,389,073 | 4db9763fc78b765c… |
| …/Eirie_Kimotahla_legs.png | 9,857,223 | 7e182c2cf7428440… |
| …/Eirie_Kimotahla_arms.png | 10,282,938 | f4f7c425522636d9… |
| …/Eirie_Kimotahla_eyes.png | 3,317,841 | f7ff2506d8916fc9… |
| …/EirieMouthMapD.jpg | 236,285 | 2204b2b3b3d8576c… |
| …/EirieMouthMapB.jpg | 285,811 | 873896c07c3b8183… |
| …/Eirie_eyes_Iris.jpg | 658,390 | c8bfaf698815fa26… |
| …/Eirie_eyes_Iris_bump.jpg | 652,068 | 19be4638005fd8aa… |
| …/Eirie_eyes_Sclera.jpg | 1,312,172 | 58db26de5d337ea4… |
| …/Eirie_eyes_Sclera_bump.jpg | 1,128,520 | 6eeb7569712173d0… |
| My Library/data/Daz 3D/Genesis 8/Female/Morphs/Grimmspring/Eirie Kimotahla Body Morph/Eirie Kimotahla Body Morph.dsf | 260,043 | 45c1ad8748e9c5f0… |
| My Library/data/Daz 3D/Genesis 8/Female/Morphs/Grimmspring/Eirie Kimotahla Head Morph/Eirie Kimotahla Head Morph.dsf | 130,318 | bc1a618f1eaeabb3… |

Structure notes:

- DAZ content layout is standard: `data/` (morph .dsf), `People/` (presets),
  `Runtime/Textures/` (maps). Install by copying `data`, `People`, `Runtime`
  into a DAZ content library (per Instructions.txt).
- The 3 poses are shipped TWICE (identical SHA-256): once under
  `Characters/Grimmspring/Eirie Kimotahla/` and once under
  `Poses/Grimmspring/` — 6 files where 3 would do. Same for the pose icons
  and the vendor icon (Eirie Kimotahla.png duplicated, Grimmspring.png
  duplicated). Sloppy packaging, ~1 MB of duplicates.
- Map filenames carry iteration numbers: `face_10`, `torso_05` — the 10th
  face revision and 5th torso revision. She was iterated, not one-shot.
- Asset metadata (main .duf `asset_info`): author `grimmspring`, revision
  `1.0`, modified `2025-02-17T20:15:21Z`. The asset id itself carries a typo:
  `Eirie Kimothala` (h/t transposed) — the vendor's own id string.
- Instructions.txt requires DAZ Studio 4.10+ and Genesis 8 Female Starter
  Essentials, and warns that "due to the characters overweight features some
  basic genesis female 8 poses will not work and overlapping or clipping will
  appear" — poses exceed limits unless limits are turned off.

## 2. COMPOSITION RECIPE (dial-by-dial, from Eirie Kimotahla.duf)

The character preset sets exactly **5 morph dials**. Nothing else. No
third-party morphs, no DAZ base body dials, no expression dials, no
corrective stack. Her shape is 100% her own two sculpted morphs.

| Dial | Source pack | Value |
|---|---|---|
| Eirie Kimotahla Head Morph (`XBMEirie Kimotahla Head Morph`) | Own custom .dsf (Grimmspring) | 1.0 |
| Eirie Kimotahla Body Morph | Own custom .dsf (Grimmspring) | 1.0 |
| PHMEyelashesLengthUpper | DAZ 3D stock (Genesis 8 Female base) | 1.0 |
| PHMEyelashesLengthLower | DAZ 3D stock | 1.0 |
| PHMEyelashesCurl | DAZ 3D stock | 1.0 |

- The preset's `scene.modifiers` list is the same 5 dials plus a
  `SkinBinding` entry pointing at
  `/data/DAZ 3D/Genesis 8/Female/Genesis8Female.dsf` — the base figure,
  which is NOT in this package.
- The 3 pose .duf files carry bone rotations only (animation data, 0 morph
  URLs). Poses do not alter her shape.
- The Skin preset (`Eirie Kimotahla Skin.duf`) is an ANOMALY — see §4. It
  binds no textures; the full skin ships inside the main character .duf.

## 3. MORPH GEOMETRY ANALYSIS

### Body morph — `Eirie Kimotahla Body Morph.dsf` (260,043 bytes)

- **16,556 deltas — every single vertex of the Genesis 8 Female base mesh
  moves.** There is no untouched region; minimum delta magnitude is 0.32.
- Magnitude (DAZ centimetres): min 0.32, p10 0.97, p25 3.13, p50 3.13,
  p75 4.61, p90 6.65, p99 15.55, max 17.78, mean 4.01.
- Only 1.0% of deltas are under 0.5; 10.8% under 1.0; 4.0% exceed 10.
  The p25 = p50 = 3.125 plateau means a large population of vertices shares
  one identical displacement magnitude — a whole region pushed out by a
  near-uniform vector (belly/gut shelf behaviour, consistent with a sculpt
  that grabs a mass and moves it as a block).
- Direction: mean |dx| 1.40, |dy| 2.94, |dz| 1.09 — the dominant axis is Y
  (up/down in DAZ space), i.e. mass hung and stacked vertically (belly drop,
  thigh/buttock volume), not just pushed outward.
- **Delta field is smooth, not dimpled:** adjacent vertex indices have mean
  cosine 0.925 (median 1.000); only 2.4% of adjacent pairs point opposite,
  0.66% strongly opposite. Median step-to-step roughness 0.078 against a
  median delta of 3.125 (~2.5% high-frequency content). This is a
  large-form sculpt. There is no dimple-scale geometry in it (see §5).
- Magnitude by vertex-index decile (0–1655 … 14904–16555): 4.50, 4.65, 4.46,
  3.51, 4.63, 4.63, 4.22, 3.34, 3.27, 2.86 — mass spread across the whole
  figure, heaviest in the low/middle deciles, tapering toward the last
  decile. (Index order tracks mesh construction order, not a named body
  region; the deciles are reported as measured, not mapped to anatomy.)
- **ERC formulas: 1,020 outputs across all 170 bones** — every bone gets
  center_point + end_point × xyz corrections, so the skeleton follows the
  morphed mass (hips, pelvis, thighs, abdomen, chest, neck, all fingers and
  toes, face rig). This is complete, standard DAZ morph authoring, not a
  raw delta dump. Formula scale factors are small per bone (e.g. hip
  0.092), i.e. joint centres shift a little while the mesh moves a lot.

### Head morph — `Eirie Kimotahla Head Morph.dsf` (130,318 bytes)

- **6,106 deltas** (vertices 2–16555, i.e. the head/face region only).
- Magnitude: min 0.0007, p10 0.31, p25 0.37, p50 0.44, p75 0.72, p90 0.90,
  p99 1.62, max 2.18, mean 0.56. 57.0% of deltas under 0.5, 94.0% under 1.0.
- Also smooth (adjacent cosine mean 0.892, median 0.988).
- **ERC formulas: 1,019 outputs across 170 bones** — same full-rig
  treatment as the body morph.
- Reading: a mature, over-40 face done with small, broad displacements
  (sub-1.0 almost everywhere), not a caricature push. The face is the
  quiet half of the sculpt; the body is the loud half (mean 4.01 vs 0.56,
  max 17.78 vs 2.18).

### What this separates

Sculpted mass vs dial-stacked mass: Eirie is entirely the former. Her
preset dials no DAZ base body morphs at all — no Breast Size, no Hip Size,
no Weight, no stock BBW dials. The 240-lb read comes from one custom
ZBrush-class sculpt per region (head, body), applied at 1.0, with full
joint-following ERC. That is why she reads as one coherent body instead of
a stack of sliders fighting each other.

## 4. SKIN / MATERIAL SETUP

Shader: **DAZ Uber Iray 1.1.0.0** on all 16 surfaces (Face, Torso, Legs,
Arms, Ears, EyeSocket, Lips, Mouth, Teeth, Irises, Sclera, Pupils, Cornea,
EyeMoisture, Fingernails, Toenails). Bindings below are from the MAIN
character .duf's `scene.materials` (`image_file` per channel) — the toolkit's
first pass looked only at `material_library` and missed them; corrected by
direct parse (see `teardown-out/material_compact.txt`).

### Diffuse maps (her own, in package)

| Surface | Diffuse map | Resolution | File size |
|---|---|---|---|
| Face (+ Lips, Ears) | Eirie_Kimotahla_face_10.png | 4096 × 4096 | 12,369,437 |
| Torso | Eirie_Kimotahla_torso_05.png | 4096 × 4096 | 10,389,073 |
| Legs (+ Toenails) | Eirie_Kimotahla_legs.png | 4096 × 4096 | 9,857,223 |
| Arms (+ Fingernails) | Eirie_Kimotahla_arms.png | 4096 × 4096 | 10,282,938 |
| EyeSocket | Eirie_Kimotahla_eyes.png | 2048 × 2048 | 3,317,841 |
| Mouth, Teeth | EirieMouthMapD.jpg | 2048 × 2048 | 236,285 |
| Irises | Eirie_eyes_Iris.jpg | 2000 × 2000 | 658,390 |
| Sclera (also Pupils) | Eirie_eyes_Sclera.jpg | 2000 × 2000 | 1,312,172 |

### Bump / specular — NOT hers, NOT in the package

Every skin surface binds the **DAZ Genesis 8 Female base maps**:

| Channel | Map (per surface) | Strength / value | In package? |
|---|---|---|---|
| Bump Strength, Face/Lips/Ears/EyeSocket | G8FBaseFaceMapB_1001.jpg | 1.5 | NO — ships with Starter Essentials |
| Bump Strength, Torso | G8FBaseTorsoMapB_1002.jpg | 1.5 | NO |
| Bump Strength, Legs/Toenails | G8FBaseLegsMapB_1003.jpg | 1.5 | NO |
| Bump Strength, Arms/Fingernails | G8FBaseArmsMapB_1004.jpg | 1.5 | NO |
| Bump Strength, Mouth/Teeth | EirieMouthMapB.jpg (own) | 1.0 | YES |
| Bump Strength, Irises | Eirie_eyes_Iris_bump.jpg (own) | 2.0 | YES |
| Bump Strength, Sclera/Pupils | Eirie_eyes_Sclera_bump.jpg (own) | 1.0 / 2.0 | YES |
| Bump Strength, Cornea | G8FBaseEyesB_1007.jpg | 0.25 | NO |
| Glossy Layered Weight + Top Coat Weight | G8FBase*MapS_100x.jpg (matching surface) | 1.0 / 0.4146154 | NO |
| **Normal Map** | — | — | **No normal map bound on any surface** |

### Scalar settings (same on all skin surfaces unless noted)

- Diffuse base colour [1, 1, 1] with map; Diffuse Roughness 0; Glossiness 1;
  Glossy Roughness 0; Glossy Weight 0; Dual Lobe Specular Weight 0.
- **Translucency Weight 0, SSS Amount 0, SSS Color [0, 0, 0]** — no
  subsurface scattering at all, despite Translucency Color being bound to
  her own diffuse map (a bound map with weight 0 does nothing). The skin
  is diffuse + bump + specular only.
- Cutout Opacity 1; Top Coat Weight 0.4146154 via the base specular map.
- Cornea / EyeMoisture carry no diffuse map of their own (Cornea reuses the
  DAZ base eye maps; EyeMoisture is mapless). Pupils oddly bind the sclera
  maps with a black [0, 0, 0] diffuse — a vendor quirk, harmless in Iray
  (pupil is occluded by the iris in practice).

### The Skin.duf anomaly (flagged, verified twice)

`Eirie Kimotahla Skin.duf` (150,255 bytes, 16 materials, 116 Uber channels
per surface in its material_library) binds **no texture to any channel**:
its `scene.materials` are bare `#Surface` references and its
`material_library` channels carry scalar defaults only (Bump Strength 1,
Translucency Weight 0, etc.). Its `image_library` lists the same 21 images
as the main .duf, but nothing references them. Applying the Skin preset
alone therefore cannot produce her skin as shipped; the working skin lives
in the main character .duf. Either the vendor exported the material preset
from a scene where the maps were applied at scene level (and DAZ dropped
the bindings on export), or the preset is simply broken. For the league's
Blender port this does not matter — we read the maps from the main .duf —
but nobody should treat the Skin.duf as a standalone skin source.

### Dependency summary

Out of the 21 images her presets reference, 11 are in the package (her own)
and 10 are DAZ base files (`G8FBase*MapB/S`, `G8FBaseEyes01/B_1007`) that
ship with Genesis 8 Starter Essentials. **Without Starter Essentials, her
skin loads diffuse-only: no bump, no specular/roughness variation.** The
league already holds partial copies of these base maps in
`signing-staging/_work/yen_tex/textures/` (Arms/Legs/Face/Mouth/Eyes bump +
specular; Torso base maps still missing there), but the authoritative source
is the Starter Essentials package.

## 5. THE CELLULITE QUESTION

**Verdict: diffuse-painted, not bump, not normal, not geometry.**

| Mechanism | Evidence | Verdict |
|---|---|---|
| (a) Diffuse painting | Her 4096² maps carry soft pink mottling and faint stretch-mark streaks, strongest in the thigh region of the legs map (see below). | YES — the only Eirie-specific cellulite mechanism in the package |
| (b) Bump micro-detail | Bump on all skin is the DAZ stock G8F base bump (`G8FBase*MapB`), strength 1.5 — the same generic skin bump every G8F base character gets, not authored for her, not in the package. | NO — generic, not cellulite |
| (c) Normal map | No normal map is bound on any surface. | NO — absent |
| (d) Geometry | Body morph delta field is smooth: adjacent-vertex cosine mean 0.925 / median 1.000; only 2.4% of adjacent pairs oppose; median roughness 0.078 vs median delta 3.125; minimum delta 0.32, only 1.0% under 0.5. No dimple-scale oscillation exists. | NO — large-form sculpt only |

### Map evidence (measured, not vibes)

Method: each 4096² skin map converted to luminance; high-pass = image minus
Gaussian blur radius 8 (removes large shading, keeps pores/mottle);
statistics computed on skin pixels only (luminance > 25, excluding black UV
background); per-256px-tile standard deviation. Machine output:
`teardown-out/cellulite_analysis.txt`, heatmaps `hp_heatmap_*.png`, crops
`cellulite_crop_*.png`.

| Map | Skin fraction | Masked high-pass std | p99 \|high-pass\| | Hottest tiles |
|---|---|---|---|---|
| Legs | 0.66 | 8.76 | 53.0 | rows 11–14, cols 7–9, std ~18–20 (coherent cluster) |
| Arms | 0.71 | 8.90 | 54.0 | scattered, std ~17–21 |
| Torso | 0.55 | 7.78 | 44.0 | scattered, std ~14–15 |
| Face | 0.75 | 6.84 | 35.0 | scattered, std ~15–17 |

Visual inspection of the hottest crops:

- **Legs tile 12×08 / 11×08 (thigh region):** smooth skin with soft,
  cloudy pink blotchiness and faint pale stretch-mark streaks. No crisp
  pit-and-rim dimples at this scale. The mottling is low-contrast and
  cloudy — it reads as cellulite at render distance because the blotches
  cluster where thighs/buttocks are, not because individual dimples are
  drawn.
- **Torso tile 03×01:** dense freckle/mole speckle (small dark dots) over a
  gradient — pore/freckle detail, not cellulite.
- **Face tiles:** the same speckle family as the torso (pores, moles,
  brows); the face map is the smoothest overall (hp std 6.84).

### How the cellulite read is actually produced

Three ingredients, none of which is a cellulite system: (1) the soft
diffuse mottling on the thighs/buttocks; (2) the sculpted mass itself —
the body morph's large smooth volumes catch light and shadow in folds
(the vendor's own instructions warn about clipping/overlap in stock
poses, i.e. the mass is doing the work); (3) the stock G8F base bump at
1.5, which supplies generic skin grain under Iray. In a Blender/Principled
port the honest reproduction is: her diffuse as base colour, a bump
derived from her diffuse luminance or the DAZ base bump once Starter
Essentials lands, and no fake normal map — inventing a cellulite normal
map would be adding a mechanism the vendor never shipped.

## 6. WHAT SHE DOES NOT COME WITH (package-proven only)

- **No Genesis 8 Female base figure.** No `Genesis8Female.dsf`, no base UV
  sets, no base bump/specular maps. She is a delta pack + skin on top of a
  base the buyer must already own (Starter Essentials). This is the single
  biggest dependency in the package.
- **No hair.** No hair mesh, no hair material, no hair preset. Promo hair is
  not in the file.
- **No clothing, shoes, or accessories.** Nothing wearable ships. (League
  default is the bare body anyway; this is a note, not a gap.)
- **No anatomy/genital morphs, no genital material slot, no gens claim.**
  The package proves nothing about anatomy either way: the G8F base figure
  is a complete nude figure, and Eirie's morphs move all 16,556 of its
  vertices, but no genital morph, genital texture, or genital material is
  in the package. Per the league's anatomy rule her anatomy leg rests on
  the separate DAZ G8F gens add-on, exactly as for the Shinteo Urbosa /
  Master Raven packs. Do not present her as anatomy-verified until a gens
  build is checked against her morphed mesh.
- **No expressions.** No expression morphs, no FACS set, no face pose
  presets. The head morph is a static sculpt.
- **No animation.** 3 static standing poses only (bone rotations, no morph
  content). No walk, no idle, no combat.
- **No Blender file, no game-ready mesh, no LODs, no physics.** No .blend,
  no .fbx/.obj/.glb, no jiggle/bone-physics data, no shape-key set beyond
  the two customs.
- **No separate eye/mouth geometry.** Eyes, lashes, brows, teeth, tongue
  are the G8F base's, driven by her skin maps and 3 stock lash dials.
- **No HD morphs beyond the two customs.** No separate high-density detail
  morphs; the body morph IS the detail, at base resolution (16,556 verts).
- **Skin.duf does not work standalone** (see §4 anomaly).
- **Licence:** RenderHub Extended Use for the product itself; the DAZ
  Interactive Licence (§4) question on the underlying G8F base content is
  still open league-wide and is not settled by this teardown.

## 7. "HOW SHE WAS MADE" — RECONSTRUCTION

A step-by-step production method consistent with every piece of evidence
above — the league's level target for future in-house modelling:

1. **Base + reference.** Start from Genesis 8 Female Starter Essentials in
   DAZ Studio 4.10+. Gather reference for a 240-lb, over-40 woman: front /
   side / back, belly hang, thigh/buttock volume, mature face (soft jaw,
   nasolabial weight, eye bags).
2. **ZBrush sculpt, two morphs.** Export the G8F base mesh to ZBrush.
   Sculpt the body as ONE morph (head separate): grab belly, thighs,
   buttocks, breasts, upper arms as masses and move them as blocks (hence
   the 3.125 plateau and Y-dominant deltas), then smooth until the delta
   field reads continuous (adjacent cosine ~0.93 is the bar). Sculpt the
   head as a second morph with small broad strokes (mean 0.56, max 2.18).
   Export both as .dsf morphs with full ERC joint-following (1,020 formula
   outputs across all 170 bones — generate them in DAZ, do not hand-write).
3. **Skin maps at 4096².** Paint 4 body maps (face, torso, legs, arms) plus
   eyes and mouth. Work at 4096²; iterate (she is on face revision 10,
   torso revision 5 — budget for double-digit revisions). Paint the
   cellulite as soft, cloudy, low-contrast mottling concentrated on the
   thighs/buttocks, plus freckle/pore speckle elsewhere; do NOT sculpt
   dimples into the mesh and do NOT paint a dedicated bump map — reuse the
   DAZ base bump at 1.5 and let the diffuse do the cellulite work. Paint
   your own iris/sclera/mouth maps (2000–2048²) with matching bump maps.
4. **Preset packaging.** Build ONE character .duf that sets the two custom
   morphs at 1.0 plus stock lash dials, and binds ALL material channels in
   the .duf's scene materials (diffuse = own maps; bump/specular =
   DAZ base maps; translucency colour = own diffuse; SSS off unless you
   mean it). Do NOT ship a Skin.duf whose material_library carries
   scalar defaults and no bindings — Eirie's is dead weight. Include 3
   standing poses; do not duplicate them under two folders.
5. **QA before shipping.** `unzip -t` the archive; parse the .duf and
   confirm every referenced image resolves inside the package or inside a
   named dependency (Starter Essentials); confirm no duplicate files by
   hash; confirm the preset loads on a clean G8F base with nothing else
   installed. Eirie fails the last two checks (duplicated poses/icons;
   Skin.duf binds nothing) — the league's bar is higher than hers here.
6. **What makes her "GTA 6 level" is not any one trick.** It is: a
   coherent single-sculpt body (no dial stack), full joint-following ERC,
   4096² iterated skin with region-specific painted detail, and restraint —
   no normal map, no SSS, no extra systems. The quality is in the sculpt
   and the paint, not in the shader graph.

## 8. D0 STATUS + WHAT IS OWED

- **D0 render: BLOCKED on the G8F base file.** `Genesis8Female.dsf` is
  nowhere on this machine (full-disk search, Dec 8 ~23:30 CST). The
  Genesis 8 Starter Essentials download lane (browser task bca63bd0,
  started ~20:49 CST) has not landed it. Without the base, Diffeomorphic
  cannot import her, her morph deltas have no mesh to apply to, and her
  materials have no UV set or base bump/specular maps.
- **Workaround attempted in this lane:** probed
  `signing-staging/laura/work_laura.blend` as a possible DAZ-order base
  mesh — it is Laura's own 23,949-vert body (geografts/anatomy), not the
  16,556-vert base, so Eirie's deltas cannot be applied to it. No pure
  G8F base mesh exists in the game project's GLBs either (all are baked
  characters). Blender 5.3.1 + Diffeomorphic `import_daz` are installed and
  ready; the missing piece is only the base file.
- **Honest D0 artifact produced instead:** a labelled status sheet at
  `~/workspace/xxxsl-review/signings2/ingame-d0-eirie-BLOCKED.png`
  (vendor promo + diffuse thumbnails + BLOCKED banner). It is NOT an
  in-engine capture and must never be presented as one.
- **Owed, in order:** (1) Genesis 8 Starter Essentials lands → (2) DAZ →
  Blender via Diffeomorphic, apply body + head morphs at 1.0 → (3) Principled
  rewire per the in-engine fix-pass standard (her diffuse + base bump at
  1.5 + base specular; no SSS) → (4) export GLB → (5) Godot 4.7.2
  `shoot_d0.gd` capture → (6) land fixed GLB + D0 capture in the repo.
  The Eirie lane re-opens for the D0 the moment the base file lands.

## PREP HISTORY (kept for the record)

- 2026-12-08 ~11:40 CST: teardown lane started; package not yet on machine.
  Toolkit built and VALIDATED on the Shinteo Urbosa G8F pack.
- 2026-12-08 14:10 CST: two watcher loops polled download/acquisition
  folders ~11:44–14:10 CST; archive had NOT landed. Purchase/download still
  pending in the browser lane.
- 2026-12-08 ~23:20 CST: archive landed via the download watch
  (Order 430601); this teardown executed on the real files.

---

# EXPANSION — FULL WORKUP (2026-12-09)

Sections 9–14 extend the teardown above into the complete record: every morph
and key measured from the files, every texture with its measured resolution
and channel role, the complete file catalogue, her customization map, her
physics specification, and the exact rebuild record. Machine evidence:
`docs/EIRIE_INVENTORY_FULL.json` (full parse of the .dsf/.duf files + measured
image sizes + SHA-256 of every file), produced by
`~/workspace/xxxsl-eirie-build/analyze_eirie.py` run 2026-12-09 against the
archive reassembled from origin/main pieces (SHA-256 verified,
`c1252a25…ea007c`).

## 9. FULL MORPH & KEY INVENTORY (every morph/key in the pack, by name)

The pack contains exactly **2 morph .dsf files** (proven by the complete file
catalogue, §11). The character preset additionally dials **3 stock base
morphs** that live in the Genesis 8 Starter Essentials pack, not in hers.
There are no other morphs, keys, or dials anywhere in her package.

### 9.1 Eirie Kimotahla Body Morph (her own .dsf)

- **File:** `data/Daz 3D/Genesis 8/Female/Morphs/Grimmspring/Eirie Kimotahla Body Morph/Eirie Kimotahla Body Morph.dsf` (260,043 bytes, SHA-256 `45c1ad8748e9c5f0…`)
- **Channel:** float, id `value`, label "Eirie Kimotahla Body Morph", group
  `/Morphs/ZBrush`, **range 0.0–1.0, clamped, step 0.01, displayed as
  percent, auto-follow on**. Preset value: **1.0**. DSF default: 0.
- **What it changes:** the whole body sculpt — belly shelf, buttocks, thighs,
  breasts, upper arms, back mass (see §3). Applied to the base body mesh
  only; face geometry is the head morph's territory.
- **Measured displacement (recomputed 2026-12-09 from the .dsf deltas):**
  16,556 deltas = every vertex of the base mesh. Magnitude (DAZ cm):
  min 0.3175, p50 3.1245, p99 15.5567, max 17.7752, mean 4.006.
  Per-axis mean |d| / max |d|: X 1.402 / 17.235, Y 2.936 / 9.541,
  Z 1.087 / 16.762 (Y-dominant = mass hung vertically, §3).
- **Most-displaced vertices (index: magnitude cm):** 10145: 17.775,
  1721: 17.604, 7312: 17.579, 1726: 17.566, 3566: 17.564, 8231: 17.561,
  7311: 17.384, 8230: 17.378, 10107: 17.351, 3616: 17.341. The top of the
  field clusters in mirrored pairs (1721/1726, 7311/7312, 8230/8231) — a
  symmetric two-sided mass (buttocks/thighs), as expected from the sculpt.
- **ERC joint-following:** 1,020 formula outputs across all 170 base bones
  (center_point + end_point corrections), so the skeleton follows the mass.

### 9.2 Eirie Kimotahla Head Morph (her own .dsf)

- **File:** `data/Daz 3D/Genesis 8/Female/Morphs/Grimmspring/Eirie Kimotahla Head Morph/Eirie Kimotahla Head Morph.dsf` (130,318 bytes, SHA-256 `bc1a618f1eaeabb3…`). Preset references it under the id `XBMEirie Kimotahla Head Morph`.
- **Channel:** float, same limits as the body morph (0.0–1.0, clamped,
  step 0.01, percent, auto-follow). Preset value: **1.0**.
- **What it changes:** the mature face sculpt only (head/face vertex region).
- **Measured displacement:** 6,106 deltas. Magnitude: min 0.0007,
  p50 0.4414, p99 1.6222, max 2.1789, mean 0.555. Per-axis mean |d|:
  X 0.162, Y 0.222, Z 0.398 (Z-dominant = face pushed forward/back in
  profile, not widened). Most-displaced vertices cluster at 2544–2720 and
  9054–9230 (mirrored face regions).
- **ERC:** 1,019 formula outputs across all 170 bones.

### 9.3 Stock lash dials (base pack, dialed by her preset at 1.0)

| Dial | Acts on | In her pack? | Preset value |
|---|---|---|---|
| PHMEyelashesLengthUpper | G8F eyelash geometry, upper lashes | NO — Genesis 8 Starter Essentials | 1.0 |
| PHMEyelashesLengthLower | G8F eyelash geometry, lower lashes | NO — Starter Essentials | 1.0 |
| PHMEyelashesCurl | G8F eyelash geometry, curl | NO — Starter Essentials | 1.0 |

### 9.4 The sixth preset entry (not a dial)

`SkinBinding` in the preset's modifier list is the skin-binding entry
pointing at `/data/DAZ 3D/Genesis 8/Female/Genesis8Female.dsf` — the base
figure itself. It carries no value and changes no shape; it is the
dependency that blocks the build until Starter Essentials lands.

### 9.5 Poses (the pack's only other "keys")

Each pose .duf is a single-frame animation: **2,965 channel entries across
186 bones** (translation + rotation channels for the full skeleton).
Non-zero keyed channels: Pose 01 = 790, Pose 02 = 846, Pose 03 = 821. Bone
rotations only in effect (translations keyed at 0); **zero morph content**
in all three. The three poses are duplicated identically under
`Characters/…` and `Poses/…` (same SHA-256, §11).

### 9.6 What is NOT in the pack (key-level, exhaustive)

No FACS units, no expressions, no visemes, no JCMs of her own, no HD
morphs, no genital/anatomy morphs, no corrective morphs. Every other key
her in-game build will carry (base FACS, base JCMs, base body dials) ships
with the Genesis 8 base figure, not with Eirie.

## 10. COMPLETE TEXTURE TABLE (measured resolutions, channel roles)

Channel roles are parsed from the main character .duf's `scene.materials`
(16 Uber Iray surfaces). "Own" = file ships in her pack; "BASE" = file ships
with Genesis 8 Starter Essentials and is only referenced.

### 10.1 Her own texture files

| File | Res | Format | Bytes | Body zone | Channel roles |
|---|---|---|---|---|---|
| Eirie_Kimotahla_face_10.png | 4096×4096 | PNG | 12,369,437 | Head | Face/Lips/Ears: Diffuse + Translucency Color |
| Eirie_Kimotahla_torso_05.png | 4096×4096 | PNG | 10,389,073 | Torso | Torso: Diffuse + Translucency Color |
| Eirie_Kimotahla_legs.png | 4096×4096 | PNG | 9,857,223 | Legs | Legs/Toenails: Diffuse + Translucency Color |
| Eirie_Kimotahla_arms.png | 4096×4096 | PNG | 10,282,938 | Arms | Arms/Fingernails: Diffuse + Translucency Color |
| Eirie_Kimotahla_eyes.png | 2048×2048 | PNG | 3,317,841 | Eye socket | EyeSocket: Diffuse + Translucency Color |
| EirieMouthMapD.jpg | 2048×2048 | JPEG | 236,285 | Mouth/teeth | Mouth/Teeth: Diffuse + Translucency Color |
| EirieMouthMapB.jpg | 2048×2048 | JPEG | 285,811 | Mouth/teeth | Mouth/Teeth: Bump Strength 1.0 |
| Eirie_eyes_Iris.jpg | 2000×2000 | JPEG | 658,390 | Iris | Irises: Diffuse + Translucency Color |
| Eirie_eyes_Iris_bump.jpg | 2000×2000 | JPEG | 652,068 | Iris | Irises: Bump Strength 2.0 |
| Eirie_eyes_Sclera.jpg | 2000×2000 | JPEG | 1,312,172 | Sclera/pupil | Sclera + Pupils: Diffuse + Translucency Color |
| Eirie_eyes_Sclera_bump.jpg | 2000×2000 | JPEG | 1,128,520 | Sclera/pupil | Sclera: Bump 1.0; Pupils: Bump 2.0 |

### 10.2 Base-pack maps she references (NOT in her pack)

| File (per surface) | Surfaces | Channel roles |
|---|---|---|
| G8FBaseFaceMapB_1001.jpg / G8FBaseFaceMapS_1001.jpg | Face, Lips, Ears, EyeSocket | Bump 1.5 / Glossy Layered Weight 1.0 + Top Coat Weight 0.4146 |
| G8FBaseTorsoMapB_1002.jpg / G8FBaseTorsoMapS_1002.jpg | Torso | same as above |
| G8FBaseLegsMapB_1003.jpg / G8FBaseLegsMapS_1003.jpg | Legs, Toenails | same as above |
| G8FBaseArmsMapB_1004.jpg / G8FBaseArmsMapS_1004.jpg | Arms, Fingernails | same; Fingernails also binds Top Coat Color to the S map |
| G8FBaseEyes01_1007.jpg / G8FBaseEyesB_1007.jpg | Cornea | Translucency Color / Bump 0.25 |
| — (no map) | EyeMoisture | no image bound on any channel |

### 10.3 UI art (not skin)

Preset icons at 400×400 PNG (character, skin, 3 poses — each duplicated
under both folders) and vendor folder icons at 200×200 PNG
(`Grimmspring.png` ×2). These are DAZ Content Library thumbnails only.

## 11. COMPLETE FILE CATALOGUE (all 33 archive files)

Archive: `eirie_kimotahla_for_genesis_8_female.zip`, 51,443,640 bytes,
SHA-256 `c1252a250be3a5fc39f7de108f7e050ef04480a15cb9738e1ecf65a863ea007c`.
Uncompressed total 52,522,338 bytes = 1,947 (Instructions.txt, archive root)
+ 52,520,391 (32 library files below). Full SHA-256 per file is in
`docs/EIRIE_INVENTORY_FULL.json`; §1 of the teardown carries the same table
with truncated hashes. Duplicates (identical hash, shipped twice): the 3
pose .duf, the 3 pose icons, the character icon, the vendor icon.

## 12. CUSTOMIZATION MAP (what can be changed, swapped, combined)

### 12.1 Her own dials

- **Body Morph and Head Morph are independent percent dials (0–100%, step
  1%).** Any partial value is a valid linear blend: e.g. Body 0.5 = half
  her mass with the base figure's proportions showing through; Head and
  Body can be mixed independently (her face on a lighter body, her body
  with the base face). As authored both channels are clamped at 1.0 in
  DAZ; in the Blender port the shape-key value can be driven past 1.0 —
  any value used in a build must be recorded in §14.
- **Lash dials** (base pack) are independent of both morphs.
- Nothing on her is fused or locked: the preset is 5 dials on a stock base
  figure, so every layer (morphs, skin, lashes) can be re-dialed or
  replaced without touching the others.

### 12.2 Stacking with the component library (additive dials)

All G8F morphs are deltas against the same 16,556-vertex base in DAZ
vertex order, so they add: final shape = base + Σ (dial value × delta).
Her two morphs therefore stack with every G8F component the league holds,
as additive dials, never overwrites:

- **SY 200 Free Morphs G8** (in repo, `binaries-pieces/sy200-g8-morphs/`):
  the full dial set applies to her unchanged; body dials add mass/shape on
  top of her sculpt, face dials add to her head morph.
- **Gymbo pair** (Fantasy Sized + Female Bodybuilder HD morphs, in repo):
  stack mechanically; artistically they pull her toward muscle mass over
  fat mass — a different body read, the boss's dial call, recorded per
  build.
- **Bimbo Lips** (in repo components feed): a lip-focused morph; stacks on
  her head morph without conflict (different vertex region emphasis).
- ERC note: in DAZ, every stacked morph's joint-following formulas apply
  together; in the Blender/Diffeomorphic port each morph lands as its own
  shape key and the stack is the sum of key values — the same additive
  rule the component system already proved on the Menat pilot.

### 12.3 Hair (she ships none)

- Her D0 is **bald by source truth**: no hair mesh, material, or preset
  exists in her pack. The vendor's promo hair is Cleo Hair for Genesis 3
  and 8 Female (named in the listing; NOT in the league library).
- Library route: any G8F-fit hair from the league's donor pool conforms to
  her head with minimal work — her head morph's displacement is small
  (max 2.18 cm), so hair fitted to the stock G8F head sits correctly on
  her morphed head via DAZ Auto-Follow in DAZ, or the wrap-transfer step
  of `docs/FITTING_SYSTEM.md` in the port. No hair is assigned to her yet;
  assignment is a boss pick from the donor pool.

### 12.4 Attire fitting notes (her body class)

- She ships **no clothing at all**; every attire is a league fit job.
- Her mass is far outside stock G8F clothing fits (belly shelf overhang,
  thigh/buttock volume; the vendor's own instructions warn of clipping in
  stock poses). DAZ Auto-Follow alone is not the league standard for her:
  fitted pieces go through the `docs/FITTING_SYSTEM.md` pipeline (wrap
  transfer + per-physique authored variants), with the belly and thigh
  regions treated as the heavy-stack case. Fitted variants register as
  ADDITIONAL attire entries; source pieces stay untouched.
- Bikini base pattern for her class: the boss's pick, OctoStash Mandy
  Bikini, refit per-body like every other piece.
- Parts-taxonomy slots (`docs/PARTS_TAXONOMY.md`): every slot is open on
  her — she arrives bare, so headwear, tops/bras, pants/shorts/tights,
  pads, gloves, footwear and team kit are all add-ons, nothing to strip
  or unfuse.

## 13. PHYSICS SPECIFICATION (project standard, scaled to her mass class)

Two layers, both the project's existing standards — no new systems.

### 13.1 Ragdoll layer (Jolt + active_ragdoll)

`addons/active_ragdoll` (ActiveRagdoll + RagdollBuilder + RagdollProfile)
on the project's Jolt physics, exactly as proven on the Frieren / Katarin /
Lucia (Sk1p) pilots (`tests/physics_ragdoll_pilot_test.gd`, 27 PASS / 0
FAIL): 15 humanoid physical bones built on her own skeleton's bone names.
Her rig is the DAZ G8F chain, so her slot map follows the Katarin (DAZ)
pattern — Hips `pelvis`, Spine `abdomenLower`, Chest `abdomenUpper`,
UpperChest `chestLower`, Neck `neckLower`, Head `head`, arms
`lShldrBend/lForearmBend/lHand` (+R), legs `lThighBend/leftShin/lFoot/lToe`
(+R) — verified against her imported skeleton at build time, and the map
actually used is recorded in §14. Preservation gate: bone names/rests and
morph lists byte-identical before/after wiring; the layer is additive
nodes only.

### 13.2 Spring-bone soft-body layer (SpringBoneSimulator3D via NaturalMotion)

The fighter layer (`modules/fighter3d/scripts/fighter/natural_motion.gd`)
hands soft-tissue bones to Godot's SpringBoneSimulator3D (VRM spring
logic). Slim-girl defaults in that code: **stiffness 2.4, drag 0.4,
gravity 0.5, radius 0.05**.

Rig reality for G8F: the base skeleton HAS pectoral bones
(`lPectoral`/`rPectoral`) — the breast chains use them as-is. It has NO
glute or belly bones. Butt and belly chains therefore use **build-time
additive spring bones** (added in the Blender build, recorded in §14,
nothing removed or renamed): two glute bones parented to `pelvis`, one
belly bone parented to `abdomenLower`, weighted to their regions (weights
derived from her body-morph delta field — the high-displacement posterior
and abdominal vertex sets), so the mass itself carries the spring.

Heavy-class parameters (per region; heavier mass = lower stiffness for
more travel, higher drag to kill oscillation, stronger gravity pull,
larger collision radius — scaled from the slim defaults, not copied):

| Chain | Bones | Stiffness | Drag | Gravity | Radius |
|---|---|---|---|---|---|
| Breast | lPectoral / rPectoral (base rig) | 1.4 | 0.50 | 0.8 | 0.07 |
| Butt | added glute spring bones (L/R) | 1.1 | 0.55 | 0.9 | 0.09 |
| Belly | added belly spring bone | 0.9 | 0.60 | 1.0 | 0.10 |
| (slim-girl defaults, for contrast) | — | 2.4 | 0.40 | 0.5 | 0.05 |

### 13.3 Proof owed with the build

(a) A physics test in the pilot pattern: preservation before/after,
15/15 physical bones, hips fall and settle, thigh body travels.
(b) A motion proof: her GLB in a game scene playing a walk clip and one
UAL2/CMU clip through the retarget layer with NaturalMotion active,
frames captured at intervals to a contact sheet at
`~/workspace/xxxsl-review/signings2/physics-eirie-contact.png`, so the
spring motion is visible across frames. Used parameter values (if tuned
during proof) replace the spec values in §14 and this section is updated
to match.

## 14. REBUILD RECORD (exact recipe — any agent can rebuild her)

1. **Libraries.** DAZ content dirs, in order: (1) Genesis 8 Starter
   Essentials library (the IM00042071-01 archive extracted; its `Content/`
   folder is the library root), (2) her pack library (the archive's
   `My Library/` contents as root). Source archives: Starter Essentials
   from the DAZ account (SKU 42071, free); her zip from repo
   `binaries-pieces/binaries-pieces/eirie/` (reassemble `cat piece-*`,
   verify SHA-256 `c1252a25…ea007c`).
2. **Import.** Blender 5.3.1, Diffeomorphic import_daz v5.3.0.
   Global settings: content dirs as above, **material method BSDF**
   (plain Principled — the DAZ "Cycles Only" node groups are the known
   in-engine defect root cause and are not used). Operator:
   `bpy.ops.daz.easy_import_daz(filepath="<lib2>/People/Genesis 8 Female/Characters/Grimmspring/Eirie Kimotahla/Eirie Kimotahla.duf")`.
   Script: `~/workspace/xxxsl-eirie-build/build_eirie.py`.
3. **Dial state.** Head Morph 1.0, Body Morph 1.0, PHMEyelashesLengthUpper
   1.0, PHMEyelashesLengthLower 1.0, PHMEyelashesCurl 1.0 — nothing else.
4. **Materials.** Diffeomorphic BSDF import of the main .duf's bindings
   (§10): her diffuse maps as base colour; base bump at strength 1.5;
   base specular maps for glossy/top-coat; NO normal map, NO SSS
   (vendor ships none — do not invent either).
5. **Render (D0).** Cycles, 800×1200, 128 samples + denoise, front,
   full body, bare (her D0: no hair exists to add). Output:
   `~/workspace/xxxsl-review/signings2/d0-eirie.png`.
6. **Export.** Official Khronos glTF exporter, GLB, embedded images,
   morphs + skins on, no Draco. Output `eirie.glb` → repo pieces +
   manifest.
7. **In-game capture.** Copy the GLB to the Godot project `models/`,
   add the `eirie` entry to `shoot_d0.gd`'s MODELS list, run
   `xvfb-run godot --display-driver x11 --rendering-driver opengl3 --resolution 800x1200 --path . -s res://shoot_d0.gd -- eirie`.
   Output: `~/workspace/xxxsl-review/signings2/ingame-d0-eirie.png`.
8. **Preservation checks.** Body mesh 16,556 verts before and after every
   step; her two morphs present as shape keys at 1.0 in the GLB; joint
   count recorded from the imported armature and matched in the GLB.
9. **Physics.** §13 values; additive spring bones listed here once built:
   _(pending build)_.
10. **Build outcome.** _(filled by the build lane on completion: GLB size
    + SHA-256, landing commit, capture paths.)_
