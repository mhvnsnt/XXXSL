# Batch A physics playground fix — 2026-12-15

Full-body front Godot in-engine captures (720x1080) in `individuals/<slug>.png`,
eye-checked against source files. No black blocks/censor bars, no hand-tooled
clothes, no 2K parts used. Capture builds only: meshopt decode + dequantize
(glTF-Transform), morph targets stripped in capture build, WebP->PNG max 1024,
transmission/clearcoat/sheen extensions dropped for Godot compatibility,
cornea/eye-moisture made transparent, explicit genital primitives removed,
bone-bounds framing/grounding, brighter 3-light rig. Source GLBs re-fetched
from mhvnsnt/physics-playground-pwa via GitHub connector download URLs; sizes
and SHA-256 match the earlier shoot-manifest.json. Western-heart roster/
intake folders for vixen/mina-ashido/parvati contain docs only, no texture
files. Blend-physics-playground holds no batch-A bodies (Scarlett is in
TeraBox per terabox/Scarlett.md).

## Per model

- **Scarlett** (`scarlett.png`) — Source: physics-playground-pwa
  examples/scarlett/Scarlett.glb. Outfit/hair: source hair (grey/white),
  no outfit mesh in source. Label: base body default, source comes with nothing.
  Fixes: was near-black because skin baseColorTexture is a grayscale
  snakefolk pattern mask and COLOR_0 grey masks (legs mean 0.11) multiplied
  it; capture build drops mask base + COLOR_0, sets a neutral skin factor,
  dark brows/lashes, light-blue iris per material name. Remaining defects:
  true skin/hair colour bake still owed from source blend (known defect in
  pwa HANDOFF: grayscale base colour); one eye dark patch, tongue out in idle.
- **Madelyn** (`madelyn.png`) — Source: examples/madelyn/Madelyn.glb.
  Outfit/hair: source hair + bunny ears, no outfit mesh in source.
  Label: base body default, source comes with nothing.
  Fixes: was dark because body/skin base textures are black/transparent
  (Blank, Makeup Shines); capture build sets skin factor from her ear
  texture tone, bone-bounds framing (bind AABB is centimetre-scale).
  Remaining: skin bake owed from original blend (known pwa defect);
  thin arms in idle pose.
- **Pond** (`pond.png`) — Source: examples/pond/Pond.glb (western-heart
  Tsuyu Asui). Outfit/hair: own green hero suit, boots, goggles, hair.
  Fixes: none needed beyond decode/lighting; front full-body readable.
  Remaining: none seen.
- **Ryusan** (`ryusan.png`) — Source: examples/ryusan/Ryusan.glb
  (western-heart Mina Ashido). Outfit/hair: source hair/horns/fur, no
  outfit mesh, 0 embedded textures in source (known WH defect flag).
  Label: base body default, source comes with nothing.
  Fixes: was pale/white back view; capture build deepens source blue/green
  material factors, front facing confirmed. Remaining: intake textures
  still missing in source; T-pose (only boxing clip embedded).
- **Tobi** (`tobi.png`) — Source: examples/tobi/Tobi.glb (western-heart
  Miruko). Outfit/hair: own hero suit, ears, white hair.
  Fixes: explicit primitive removed, front framing. Remaining: suit
  bottom is minimal in source texture; T-pose (boxing clip only).
- **Menajerii** (`menajerii.png`) — Source: examples/menajerii/
  Menajerii.glb (western-heart Vixen). Outfit/hair: own harness/top/
  bottom/garter/stocking/heels/choker/gloves/hair; duplicate wardrobe
  layers (second bra/pantie/heels/boots/bodysuit/suit/strand shells)
  hidden so one set shows. Fixes: was white untextured — source has
  0 embedded textures (known WH defect flag, owner-flagged 2026-10-23);
  same-name material textures restored from Megami's identical part set
  (Face/Torso/Legs/Arms/top/bottom/garter/socks/heels/choker), dark
  factors for untextured hair/straps. Remaining: outfit lace renders
  mostly white (donor lace alpha), forearms/hands largely missing in
  idle, true Vixen intake textures still owed on WH side.
- **Megami** (`megami.png`) — Source: latest western-heart/physics build
  megami-final-combine-v2.glb (143,584,388 B, afro v4 default hair,
  14 tattoos, V25 head) staged in 3d-show-ep1/models, not the older
  served examples/megami/Megami.glb. Outfit/hair: own yellow top, tan
  pants, gauntlets, boots, goggles, afro; straight-hair/strand switches
  hidden. Fixes: afro+goggles floated above head (separate afro armature
  offset); afro root joint translated down 0.45 and goggles reseated.
  Remaining: goggles sit over eyes/forehead low; tattoos visible on arms,
  torso tattoos covered by outfit.
- **Chatur** (`chatur.png`) — Source: examples/chatur/Chatur.glb
  (western-heart Rahkasa). Outfit/hair: none separate; single grey
  multi-arm spirit body with own body/head/eye textures.
  Label: base body default, source comes with nothing.
  Fixes: decode + lighting; front idle readable. Remaining: emission
  texture washes upper body white; grey is source colour.
- **Lae'zel** (`lae-zel.png`) — Source: examples/laezel/laezel_real.glb.
  Outfit/hair: none in source (body + eye moisture only, 0 images,
  clay/procedural, 101/119 textures missing per models.json).
  Label: base body default, source comes with nothing.
  Fixes: was white silhouette; capture build sets grey-green githyanki
  factor so face/body read. Remaining: no hair, outfit, or textures in
  source; real textures blocked upstream.
- **Jessy 2.0** (`jessy-2-0.png`) — Source: examples/jessy/
  jessy_phone.glb. Outfit/hair: own red top, blue pants, brown hair.
  Fixes: metallic clamp on clothes, cornea/eye handling. Remaining:
  face reads yellow/mask-like with dark eyes (source stylisation),
  framing slightly small.
- **Yeah!-Chan** (`yeah-chan-gal.png`) — Source: examples/yeahgal/
  yeahgal_phone.glb. Outfit/hair: own green hoodie, glasses, socks,
  shoes; green body is source colour. Fixes: explicit primitive
  removed, scale normalised (bind height ~5.2). Remaining: grey patches
  on shorts/legs are source materials; no hair mesh separate from hood.
- **Spooki** (`spooki.png`) — Source: examples/spooki/spooki_phone.glb.
  Outfit/hair: own hair/flame, panties; shirt/sweater hidden in capture
  build. Fixes: was fragments only — ~10x scale, bone bounds unusable,
  COLOR_1 is the real vertex paint (promoted to COLOR_0), camera pulled
  back. Remaining defects (not clean): breast/tail bone stretch in the
  source mesh renders shirt/sweater as a solid disc and the body as a
  white ghost-tail form with head largely hidden behind chest; idle and
  rest poses in Blender show the same stretched dimensions, so this is
  in the source file, not the capture. Needs source blend re-export.
- **Essi** (`essi.png`) — Source: examples/essi/Essi.glb. Outfit/hair:
  own jester costume, pink twin-tails, baton. Fixes: face/body was black
  because Essi_Body base texture is a black decal map; capture build
  drops it and sets skin factor; eye-shadow alpha cutout, cornea
  transparent. Remaining: jester hat not visible in idle (twin-tails sit
  at hips), bald-looking head, baton floats beside her.
- **Poppy** (`poppy.png`) — Source: examples/poppy/Poppy.glb. Outfit/
  hair: own cow costume set (choker/headband/legs/pants/top) chosen over
  duplicate cheerleader set; PHYSICS_HAIR collision mesh and explicit
  mesh hidden. Fixes: was hair-huge/body-tiny fragments — bone-bounds
  framing, body/hair were black (wet-skin decal texture / alpha hair);
  capture build sets skin and brown hair factors. Remaining: hair reads
  mostly as cow ears/horns, T-pose, small stature scale-normalised.

## Summary
13 of 14 readable full-body front with own outfit/hair or labelled
base-body-default state. Spooki remains defective in source (above).
No repo landing done; parent synthesizes.
