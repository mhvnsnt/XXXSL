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
