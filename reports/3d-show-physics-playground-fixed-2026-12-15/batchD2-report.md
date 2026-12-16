# Batch D remaining eight, fixed captures, 2026-12-15

Models: Grussy, Desert Gobbo, Lizzy, Hara, Matara Kan, Juniper Actias,
Pantera, Mariposa. Captures: `individuals/<slug>.png` (720x1080, front,
full-body, Godot 4.5.1 in-engine, eye-checked on `batchD2-sheet.jpg`,
`*` = base body default, source comes with nothing). No black blocks.
No hand-tooled clothes. No repo landing.

## Method
- Sources re-pulled from mhvnsnt/physics-playground-pwa `examples/<dir>/`
  (Grussy, DesertGobbo, Lizzy, Hara, MataraKan, JuniperActias) and
  mhvnsnt/western-heart `game/assets/models/` (pantera, mariposa).
  SHA-256 and byte size of every file match `physics-playground/
  shoot-manifest.json` exactly.
- Capture builds only (glTF-Transform, `work-batchD2/decode.mjs` +
  `config.json`): meshopt decode + dequantize, authored morph weights
  baked into POSITION/NORMAL then targets stripped, transmission/
  clearcoat/sheen/anisotropy extensions dropped for Godot, textured
  materials shipped metallic=1 clamped to 0.05 (they rendered black),
  eye-moisture made transparent, no-material lash prims given a dark
  material. Own hair/outfit meshes the old script hid by name
  (dress_/lingerie/swimsuit/school_/bunny/physics_hair) are all shown;
  only explicit, backdrop/plinth/prop and duplicate wardrobe-variant
  meshes are hidden, named per model below.
- Wardrobe-variant files (Matara Kan, Juniper Actias) carry several
  full outfit sets at once; the Def (default) set is shown and the
  Casual/Bikini/Armor/Etc/Swimsuit variants hidden, one set only.
- Framing: bone-bounds grounding with per-model distance/offset
  correction where stray bones (hair/antenna/mask) skewed the box.

## Per model
- **Grussy** (`grussy.png`) — base body default, source comes with
  nothing. Source has no outfit or hair mesh: body, exo arms/legs,
  nails, grey sphere head (DarknessEye/DarknessMouth spheres are her
  head form; hiding them leaves floating white eyes, so they stay).
  T-pose, only a MouthAction clip in source. Defect: grey sphere
  head, no face detail in source.
- **Desert Gobbo** (`desert-gobbo.png`) — own outfit/hair: teal bra,
  belt, loincloth, gold straps/bracelets/collar/earrings, red hair,
  big ears. Hid only the Gold_Artefact prop. Front, full body.
- **Lizzy** (`lizzy.png`) — own outfit/hair: white jacket, top,
  shorts, shoes, green tentacle hair, crown, glasses, facemask.
  Nothing hidden. Front, full body.
- **Hara** (`hara.png`) — own outfit/hair: teal Nova hair, jeweled
  oni mask/horns, top, stockings. Hid the baked-in purple backdrop
  Plane. Source ships no bottoms and explicit anatomy is part of the
  single torso primitive (no hide morph), so capture build removes
  the explicit faces only (2,548 tris in a pelvis box); small pelvis
  patch remains where they were. No black block.
- **Matara Kan** (`matara-kan.png`) — own Def outfit/hair: black
  DefTop/DefSkirt with pink fur, long white hair, antennae, spine
  claws. Hid plinth Cylinder, Casual jacket/jeans/turtleneck,
  Glasses, Swimsuit variants, duplicate claw sleeves and the
  BrowWrap shell that covered her face. `Gold metal (Imperfections)`
  material shipped with no colour/texture; capture build sets a gold
  factor from its name. Defect: left spine claw tips crop at frame
  edge.
- **Juniper Actias** (`juniper-actias.png`) — own Def outfit/hair:
  black/white DefBodysuit + dress add + belt, white Hair (Long/
  Short/Tails variants hidden), antennae, head wings, arm/neck fur,
  green chitin legs/arms, abdomen. Hid plinth Cylinder, Knife prop,
  Armor/BikiniBra/Casual/Etc variants, BrowWrap shell, PenisPhysics
  mesh and the explicit `JuniperNeck.1001` primitive; her own
  BikiniPanties kept under the dress. Explicit faces in the torso
  primitive also removed in capture build. Front, full body, face
  readable (was black blocks + plinth before).
- **Pantera** (`pantera-western.png`) — own outfit: panther head,
  purple pants, belt, boots, glove parts, fur, logo. Idle clip
  played (slight 3/4 turn is the idle pose). Metallic clamp fixed
  the black materials. Nothing hidden.
- **Mariposa** (`mariposa-western.png`) — own outfit baked into the
  single Tripo mesh: butterfly wings, top, bottoms, boots, long
  hair. Rotated 180 degrees to front (old capture was back-turned),
  metallic clamp. Defect: statue mesh, no separate parts.

## Files
- `individuals/`: grussy, desert-gobbo, lizzy, hara, matara-kan,
  juniper-actias, pantera-western, mariposa-western (.png each)
- `batchD2-sheet.jpg` labelled contact sheet
- `work-batchD2/`: config.json (per-model hide/remove/framing choices),
  decode.mjs, fetch.py, shoot.json, godot-proof/shoot.gd
- Capture-build GLBs and re-pulled sources were scratch only and were
  cleared after capture; sources remain in physics-playground-pwa and
  western-heart. Note: the 2-minute disk sweep repeatedly deleted
  `decoded/`, `src/` and `node_modules` mid-run; capture builds were
  renamed `capbuild/` and decode+capture chained to finish.
- Board unchanged: XXXSL overall ~45%, models in game ~4%.
