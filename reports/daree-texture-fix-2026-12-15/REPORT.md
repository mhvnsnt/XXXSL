# Da'ree texture fix — 2026-12-15

Pictures: `da-ree-fullbody.png`, `da-ree-face-closeup.png` (Godot 4.5.1 in-engine,
720x1080, front, no black blocks). Before: `physics-playground-fixed/individuals/da-ree.png`
(white/grey skin, black suit blob, white legs with brown patches, grey hair, white face).

## Diagnosis (served GLB vs source blend)

Served `examples/daree/Daree.glb` (14,465,956 B, sha256
`d84b003b558c3563b20749d180f78ead3da2c69b20002038af36db4615d938f6`) was exported from
`Daree.blend` (291,790,873 B, release `model-intake-20261108`, Blender 4.05 file).
Disk quota on this machine repeatedly blocked storing the 292 MB blend
(`disk quota exceeded` at 16-114 MB on three attempts), so the blend was
stream-decompressed (zstd) and its material node trees extracted with a DNA
parser (`work/blend_mats.py`): 43 materials, node/link/socket values read
directly from source. No blend bytes were kept.

Root cause: her source shaders are complex Mix/ColorRamp/vertex-color-mask
trees (Face 72 nodes, HairMesh.001 146 nodes, SuitMAT 21 nodes). The glTF
exporter flattened each tree to a single texture/factor and picked the wrong
branch inputs:

- SuitMAT base color = `TauSymbolSimple-..._roughness` (a tau-symbol
  roughness mask); the real suit paint mask
  `SuitThing_4Paint_SuitMAT_BaseColor_sRGB` was wired as metallic-roughness.
  In source the paint mask drives a ColorRamp into Mix nodes: red
  `[0.873,0.021,0.023]` vs light grey `[0.786,0.786,0.786]`, with a dark-red
  tau overlay `[0.5,0.006,0.010]`. Exported result: black/grey blob suit.
- Torso base color = `Nipples` overlay texture (near-black) — black torso.
  Real torso detail map `G8FBaseTorsoMapS_1002` sat unused in the GLB
  (only referenced by clearcoat/specular branches in source).
- Face had no base texture at all, just a pale factor — white face.
  Real face map `G8_1FBaseFaceMapS_1001` unused in the GLB.
- Legs/Arms base = peach `ToonT_Legs`/`ToonT_Arms` alone. In source those
  are one ingredient mixed (factor 0.375) with Luna base color, converted to
  BW, and mixed into blue skin colors: dark blue `[0.055,0.082,0.236]`,
  blue `[0.233,0.317,0.801]`, magenta `[0.724,0.331,0.632]`, masked by
  vertex colors and the `Mark` texture. Her skin is blue-purple, not peach
  and not white. Peach toon alone under bright capture lights = white legs
  with brown patches.
- HairMesh.001 exported as flat grey factor `[0.82,0.82,0.85]`. Source hair
  color is dark brown `[0.1865,0.0935,0.0671]` (Hue/Saturation node) with
  peach specular tint; BrowsDeets (hair helm/braids) outputs a Principled
  Hair BSDF (melanin 0.8, redness 1.0), not its peach Principled base.
- Tiny Iris exported black with white emissive — glowing white eyes.
  Source iris colour is dark grey `[0.058,0.058,0.058]`, emission 0.
- Clearcoat/sheen/specular/transmission extensions and a 100x-tiled skin
  normal added further artifacts in Godot.

## Fix (capture build only, `work/Daree-fixed.glb`, 34,414,196 B)

Built from the served GLB with glTF-Transform (meshopt decode, dequantize,
morph default weights baked, animations stripped, weld+simplify 0.35,
WebP->PNG 512, exotic extensions stripped). Source files untouched.
Original textures and original node colors only; no hand-tooled clothes,
no invented colors:

- SuitMAT base rewired to the real suit paint mask, colorized with the
  source Mix colors (dark paint -> red, light paint -> light grey),
  alpha OPAQUE, metallic-roughness texture dropped.
- Torso/Face base rewired to their real G8 detail maps, colorized with the
  source skin blues (dark blue -> blue ramp over the grayscale detail).
- Legs/Arms keep their ToonT maps with a blue tint factor, matching the
  source blue-skin mix direction.
- Hair factor set to source dark brown; BrowsDeets (hair helm/braids) same;
  Brows darkened; Laurel crown restored to its gold factor
  `[0.5746,0.2269,0.0506]` (alpha texture was rendering it black).
- Iris dark grey, emissive zeroed; sclera near-white.
- One outfit kept: WaterCaste suit + leggings + gloves, laurel crown,
  braid ties. Hidden: Goddess dress + accessories, swimsuit duplicate,
  COL_ collision meshes, PHYS- chain, hair deform planes, display plinth.
  Female anatomy as authored, covered by her own suit; no male parts,
  no black blocks.

Result (eye-checked): blue skin, brown hair, white suit/leggings/gloves
with red trim, gold laurel. That matches the source node colors.

## Remaining defects / limits (plain)

- This is a faithful approximation, not a bake of the full shader trees.
  Lost in glTF flattening: vertex-color skin masks (magenta/blue zones),
  `Mark` forehead marking, freckles (`Wreckles.F`), eye shadow, red lips
  `[0.399,0.003,0.015]`, tau-symbol suit overlay, hair strand gradient/
  alpha (`Hair_Test.png` not in GLB), subsurface/coat/sheen response.
  Exact restoration needs a texture bake from the source blend in Blender,
  which needs ~300 MB of quota headroom this machine did not have tonight.
- Eyes still read mostly white: the Tiny Eye sclera primitive covers the
  iris at authored morph weights (same in the before picture). Needs eye
  morph/primitive work in the source, not a texture fix.
- Suit white areas blow out slightly under capture lights; white is the
  source design color there.
- Capture build is simplified (0.35) and morphs/animations stripped;
  it is a proof build, not a game-ready import.

## XXXSL landing

Da'ree is roster #321, QUEUED, not yet pulled into XXXSL
(`registry/ROSTER_MASTER.md`). This report + pictures land under
`reports/daree-texture-fix-2026-12-15/` in mhvnsnt/XXXSL main as the
texture-fix record; the model itself still enters through the normal
gate + registry pull, with the blend bake above as the known next step.
Board unchanged (~45% / models ~4%).

## Ranked next steps

1. Bake Face/Torso/Legs/Arms/SuitMAT/Hair base color from `Daree.blend`
   in Blender (needs quota headroom or another machine), re-export with
   baked textures, re-shoot. This is the only route to exact source look.
2. Fix Tiny Eye iris/sclera layering in source, then re-export.
3. Pull Da'ree through the XXXSL gate with the baked build; wire
   WaterCaste suit/leggings/gloves as separate parts, Goddess dress and
   swimsuit as alternate attires.
