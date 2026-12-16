# Daldri eyes/textures fix — 2026-12-15

## Root cause
Served `mhvnsnt/physics-playground-pwa examples/daldri/Daldri.glb`
(3,863,112 B, sha256 51cec872…c153, matches batchB inventory) is a
texture-reduced export whose complex Blender shader trees were dropped
by the glTF exporter:
- `Eye glass` (cornea) exported opaque white, covering the irises.
- `Blue iris` / `Blue iris.001` gradient + Hue/Saturation (hue 0.84,
  blue→pink) exported with no base colour (white).
- `Daldri Face.002` base colour was the `Daldri Makeup` map; the real
  face diffuse was absent from the GLB's 13 images (31 in source).
- `Hair with red` pink gradient ramp exported as the white strand
  texture only (white hair); alpha blend instead of source opaque.
- `Daldri Skin.001` (ears) lost its solid purple base colour.
- `Stockings` used the raw black `Hyouga socks` texture; source runs
  it through a colour ramp to light purple-pink.
- Vertex colours (shader masks: Shine/Attribute/Blush) exported as
  COLOR_0 and multiplied into base colour in-engine (patchiness).

## Source recovered
`daldri_likeness.blend` (116,872,909 B, sha256 7f80abf3…0a9) from
mhvnsnt/clouddog-storage release `ppw-work-likeness-pilot1-20261115`,
derived from Daldri_Final_2.02 (SmutBase, CC BY-NC-ND 4.0). The
untouched original blend was not in physics-playground-pwa /
western-heart releases (searched). Ground-truth look: repo
`docs/daldri/textured-showcase/` renders (purple skin, pink hair,
pink/magenta iris, black sclera). Material node trees read directly
from the blend (Blender 5.3.1): face diffuse = `Daldri Face.002`
(makeup mix factor 0 = off), hair ramp (1,0.776,0.965)→
(0.559,0.062,0.207) along U (U correlates -0.99 with height),
stockings ramp (0.635,0.402,0.631)→white over Hyouga socks,
ears solid (0.445,0.127,0.584) linear, iris ramps hue-shifted +0.34.

## Fix (work/patch_glb.py, work/make_textures.py)
Patched the served GLB in place — geometry, rig (1,047 joints),
28 unique morphs and default morph weights untouched:
- Eye glass: alpha BLEND, base [1,1,1,0.08], roughness 0.05
  (transparent cornea, irises show).
- Blue iris / Blue iris.001 (split back into two materials):
  hue-shifted source ramp colours, dark + bright pink rings.
- Face: original `Daldri Face.002` diffuse extracted from blend
  (2048→1024), makeup base + wrong metallicRoughness removed.
- Hair: source gradient ramp texture along U, opaque, non-metallic
  in-engine; Material.003 solid source pink; eyebrows solid source
  pink (strand-texture multiply removed).
- Ears solid source purple. Stockings ramp-transformed source socks.
- COLOR_0 removed from 14 prims (masks, not tint).
- Skin/face/hair roughness raised + normal scale tamed for Godot
  specular blowout (source 0.3 principled + tiled detail normal).

## Proof (Godot 4.5.1, gl_compatibility, eye-checked)
Capture build = Blender import of fixed GLB, armature removed,
morphs kept (Godot cannot read EXT_meshopt_compression /
KHR_mesh_quantization; fixed GLB itself keeps meshopt + morphs).
- daldri-fixed-fullbody.png sha256 dcb37050…a24f
- daldri-fixed-face.png sha256 8cb35f50…8720
- daldri-fixed-threequarter.png sha256 51a5fa8d…2304
Result: pink gradient hair, pink irises visible through transparent
corneas, purple skin/face with original face diffuse, light
purple-pink stockings. No black blocks, no hand-tooled parts.

## Files
- Daldri-fixed.glb 3,961,156 B sha256 a83192c9…89e2f
- PNGs above; work/patch_glb.py, work/make_textures.py,
  work/inspect_blend.py, work/inspect2.py, work/extract_imgs.py,
  godot-proof/shoot.gd

## Remaining defects (pre-existing in served GLB, not texture)
- Served GLB is a 31-mesh subset; full hair/back layers and most
  accessories of the 538-mesh source are absent (left side of head
  reads bald in closeup). Restoring them needs re-export from blend.
- Skin pokes through stockings at shins; one shoe visible, small
  tongue mesh at feet (bind-pose subset geometry).
- Morphs 28 unique vs 106 source keys; 0 animations (unchanged).
- Blush vertex-colour mix not baked into face/body diffuse.
- Stored scale ~3.0 m tall in Godot AABB (known unverified scale).
