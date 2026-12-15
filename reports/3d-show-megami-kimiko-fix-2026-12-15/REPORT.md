# Megami + Kimiko defect fix, 2026-12-15 (from XXXSL 811ce47b captures)

## Megami root cause + fix
Served Megami.glb is a cut build: Top/Bottom/Gauntlet/Goggles/Shoes/Hair
materials lost their textures (white/grey), strand hair uncolored, cornea
opaque white over iris. Rewired from her own master source build
model-blend-master.glb (mhvnsnt/physics-playground-pwa release
megami-source-parvati-20261116, 86 images, full clothing textures):
meshopt decode + dequantize (glTF-Transform 4.5.1), WebP->PNG preserving
alpha, lace alpha MASK, cornea/eyemoisture transparent (iris visible),
duplicate wardrobe layers removed (Bra/Bra2/Body Suit/Gloves/Heels/
Pantie/Stocking/Hair.001/strand shells/Plane), Flora bangs prims dropped
(beard-like front strands), morph targets stripped in capture build
(474 preserved in source), grounded at measured height (Godot skinned
AABB is bind-pose and caused the float).
Result: yellow top, tan pants, brown gauntlets/boots, goggles, textured
hair cap, eyes with iris, feet on floor. Eye-checked front/tq/face/video.

## Kimiko refit
Actual WWE 2K26 Thea Hail parts, no hand-tooled clothes. Fixes vs 811ce47b:
DAZ bone landmarks corrected (lShin/lCollar/lShldrBend/lHand; previous
'.l' filter missed all), body profile includes breast/areola/nipple/
abdomen (bust front was excluded), profile clamps widened, brassiere
lowered 13cm over bust + 28mm clearance, tights 20mm, boots raised +
depth preserved, body-hide threshold matched to clearance, shoes excluded
from body-hide (shin holes), cornea transparent (iris visible).
Measured: brassiere/tights/wrist inside-verts 0, median clearance
28/20/8mm. Fishnet intact, top covers, grounded.
Remaining defects: boots still patchy at shin/ankle (150 shoe verts inside
body, fishnet shows through gaps); KirikoIdle pose clips attire + lashes
detach, so captures/video are bind-pose turntable; eyelash line sits low.
Neither girl counts fully clean in-engine yet; Megami presentation-clean
in bind pose, Kimiko close with boot/idle defects named.

## Files
pictures/: megami/kimiko fullbody-front, fullbody-threequarter, face,
megami-movement.mp4, kimiko-movement.mp4 (60-frame turntables).
fix2/: megami-fixed-pruned.glb (29.8MB), kimiko-fixed.glb,
fit/godot-proof/models/kimiko_2k26_thea_fitted.glb + kimiko_body_hide.glb,
fit_kimiko2.py, fix_mats.py, shoot2.gd.
Board unchanged ~45% overall / models ~4%.
