# Batch B physics playground fixes, 2026-12-15

Models: Qhala, O'rn, MrSmith, KirillVolkov, Baigo, Lestya, BioFemale,
Succubus, Studio Female, Build-A-Bod Female, Wolf womens, Wolf werewolf,
Yeah boy, Adri. Captures: `individuals/<slug>.png` (720x1080, full-body,
front view, Godot 4.5.1 in-engine, eye-checked), contact sheet
`batchB-sheet.jpg` (`*` = base body default, source comes with nothing).
No black censor blocks. No hand-tooled clothes. No repo landing.

## Method / root causes found
- Sources re-pulled from mhvnsnt/physics-playground-pwa `examples/<dir>/`
  (local copies had been swept after the first capture round); SHA-256 of
  every original matched `physics-playground/shoot-manifest.json`.
- Prior capture build stripped morph targets WITHOUT baking their default
  weights, destroying authored body/face shape (Yeah boy, Succubus, O'rn,
  BioFemale, Baigo eyes, Kirill clothing). Fix: bake weighted morphs into
  POSITION/NORMAL, then strip targets (capture build only, `work/decode.mjs`,
  per-model choices in `work/config.json`).
- Prior build hid outfit-named meshes (dress/lingerie/swimsuit/...) and
  added black blocks. Fix: hide only explicit/duplicate/wardrobe-variant
  meshes named per model below; explicit primitives removed by material.
- Qhala/Kirill back views were caused by a 180-degree rotation in the old
  shoot script. Removed; both now front.
- Several idle animations offset clothing/head attachments vs the body
  (duplicate skins per part). Where idle broke the look, capture is the
  clean bind pose and that defect is named per model.

## Per model

### Qhala — base body default, source comes with nothing
Source: `examples/qhala/Qhala.glb` (also checked Qhala_complete.glb and
Qhala_ual_phone.glb: same 8 meshes, no hair/outfit in any variant).
Fixes: front view (was back), morphs baked, no blocks.
Defects: no hair/clothes exist in source; body texture is the purple/neon
suit-like skin. QhalaIdle in Godot deforms arms into spikes and blows the
mouth/tongue up pink, so capture is bind T-pose; idle needs rig repair
(8 duplicate skins) before game use.

### O'rn
Source: `examples/orn/Orn.glb` (only file). Full outfit in source:
shoulderpads, leather/fabric, red cape, sword, hair, teeth, eyes.
Fixes: material rewiring — diffuse maps were wired to emissive, white
alpha maps to base color (white cape), displacement maps to normal.
Moved diffuse->base, dropped displacement normals, hair_front->hair base,
fabric/leather metallic=0. Cape is red again, hair/armor/sword readable,
morph-baked face/body, idle pose, front.
Defects: body/face very dark red-black (source base color factor
0.007,0,0.002, no body texture); face detail hard to read.

### MrSmith
Source: `examples/mrsmith/MrSmith.glb`. Full suit in source.
Fixes: removed explicit `Mr.Smith_shaft` primitive (was censored before),
hid duplicate `suit_hat` (newsboy cap kept), morphs baked, front, no block.
Defects: idle offsets hair/cap behind the head, so capture is bind pose;
grey hair alpha looks noisy; cap sits inside hair and barely reads.

### KirillVolkov
Source: `examples/kirillvolkov/KirillVolkov.glb`.
Fixes: front view (was back), hid duplicate unskinned body, duplicate
eye/brow, hair1/hair2/Plane.003 hair cards; balaclava kept as his head
piece; sweats/gloves/sock/shoe kept; morphs baked; bind pose (idle
separates clothing from body).
Defects: face covered by balaclava (source piece); only one shoe and one
glove in source; shirtless (TopStripes piece does not read as a top);
pale washed skin; explicit anatomy pokes through the sweats (part of the
single body primitive, no genital-hide morph in this file) — needs a
source-level fix, not a black block.

### Baigo
Source: `examples/baigo/Baigo.glb`. Wardrobe variants all visible at once
in source (Top 01/02/03, Bottom 01/02/03, Hair 01/02, Glasses+Sunglasses).
Fixes: chose one set (Top 01 tank, Bottom 03 white pants, Hair 01,
Glasses), hid other variants + Condom mesh, set source `Genital Hide`
morph to 1 and baked it, eye morphs baked, bind pose (idle bends arms
wrong), front, no block.
Defects: skin is red (source Skin factor 0.80,0.11,0.15, no skin diffuse);
small pink mark remains at pants front; glasses read as white eyes.

### Lestya
Source: `examples/lestya/Lestya.glb`. Own clothes/hair/shoes/bracelet.
Fixes: morph/shape kept, idle pose, front, grounded by bone bounds, no block.
Defects: one pink shoe, other foot bare/grey (source shoes mesh); skin
grey-purple and face dark from source textures.

### BioFemale — base body default, source comes with nothing
Source: `examples/biofemale/BioFemale.glb`. Genesis 8 Female body +
eyelashes only; no hair, no clothes in file.
Fixes: 410 morphs baked at authored weights (real body shape restored),
gore diffuse/normal/roughness textures kept, idle pose, front, no block.
Defects: bald gore base body is the source; outfit/hair must come from
parts, none in this file.

### Succubus
Source: `examples/succubus/Succubus.glb`. Own outfit in source: bra top,
underwear, stockings, sleeves, arm straps, choker, stiletto heels, hair,
horns, wings, tail, collar.
Fixes: hid explicit FemGens mesh and duplicate (2) eyes/lashes/mouth,
163-morph body baked at authored weight, idle pose, front, no block.
Defects: wings make her small in frame; tail mostly hidden behind legs.

### Studio Female — base body default, source comes with nothing
Source: `examples/studio-female/studio_female_clip.glb`. Body + eyes only,
one untextured skin material, no hair/clothes in file.
Fixes: front, full body, no block.
Defects: skin washes near-white under capture lighting (source factor
0.85,0.65,0.55, no texture); eyes untextured.

### Build-A-Bod Female — base body default, source comes with nothing
Source: `examples/buildabod/buildabod_phone_clip.glb`. Single G3F mesh,
zero materials/textures/hair/clothes in file.
Fixes: assigned a neutral skin-tone material for capture only (source has
none; not clothing), front, no block.
Defects: T-pose (authored clip is not an idle), face/body detail is
untextured geometry only.

### Wolf womens
Source: `examples/wolf-womens/wolf_womens_phone.glb` (static, unskinned).
Own cloth top/thong, hair, hat, ears, paws, claws in source.
Fixes: hid explicit Nsfw node (Object_9), front, no block.
Defects: T-pose static mesh, no rig/animation in file; white pelvis fur
patch reads plain.

### Wolf werewolf
Source: `examples/wolf-werewolf/wolf_werewolf_phone.glb` (single skinned
mesh, same part set as Wolf womens).
Fixes: removed Nsfw primitive, front, no block.
Defects: T-pose in capture (authored idle not played); same plain white
pelvis fur.

### Yeah boy
Source: `examples/yeahboy/yeahboy_phone.glb`. Own outfit: hoodie,
sportsbra, g-string, fishnets, socks, shoes, bowtie, glasses, hairbun.
Fixes: removed source-baked Censorbar + BreastsCensorbar (the white/black
bars were in the model itself), hid explicit Dick/areolas/nipples meshes,
morphs baked at authored weights, front, no blocks.
Defects: bright green body/hoodie is the source material design
(emissive green), not a capture error; legs/socks read flat grey
(White material + vertex colors); face is a green mask-like head.

### Adri — base body default, source comes with nothing
Source: `examples/adri/Adri-gp-restored.glb` used instead of Adri.glb
(same single body mesh, larger restored JPG/PNG textures; Adri_study_phone
also same mesh). No hair/clothes in any variant.
Fixes: removed explicit GP_Torso/GP_Torso_Back primitives, front, face
readable, no block.
Defects: bald base body; small pelvis gap where the GP primitive was
removed; skin pale/washed; eyes look sideways.

## Files
- `individuals/`: qhala, o-rn, mrsmith, kirillvolkov, baigo, lestya,
  biofemale, succubus, studio-female, build-a-bod-female, wolf-womens,
  wolf-werewolf, yeah-boy, adri (.png each)
- `batchB-sheet.jpg` labelled contact sheet (* = base body default,
  source comes with nothing)
- `work/`: config.json (per-model hide/remove/morph choices), decode.mjs,
  fetch.py, inspect.py + inspect-all.txt, materials.txt, crop_copy.py,
  godot-proof/shoot.gd
- Decoded capture GLBs and re-pulled sources were scratch only and were
  cleared after capture; sources remain in mhvnsnt/physics-playground-pwa.
