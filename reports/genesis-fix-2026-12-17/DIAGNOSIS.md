# AC breast animation direction — diagnosis + fix (Dec 17, fix lane A)

## What was wrong (plain words)

The old proof driver did:

```gdscript
skeleton.set_bone_pose_rotation(bi, Quaternion(Vector3.RIGHT, deg_to_rad(deg)))
```

In Godot 4, `set_bone_pose_rotation()` sets the bone's **absolute local
rotation** — the pose starts at the rest rotation, it does not add on top of
it. The pectoral bones have a large rest orientation (their local frame is
turned ~90°+ from the parent), so handing them a bare ±9° quaternion threw
the rest orientation away completely. The breasts were not animating in the
wrong direction so much as **collapsed**: breast-weighted verts were yanked
~30 cm up and back into the chest at every frame, including frame 0 at
0 degrees (visible in the old `ac_breast_00.png` as flat triangular
breasts). Whatever small motion remained on top of that collapse read as
"wrong direction."

Two more things had to be gotten right once rest is composed back in:

1. **Axis**: DAZ `rotation/x` is about the DAZ bone's local X axis. In the
   exported GLB that axis is the bone-local **−X** (see evidence below), so
   the delta is `Quaternion(Vector3.RIGHT, -deg)`, not `+deg`.
2. **Sign meaning**: DAZ `rotation/x` **positive = breasts drop**,
   negative = lift. The curve therefore starts with a drop (+8.55°), then
   overshoots up (−9.31°), then damped rebounds — a normal bounce cycle.
   Same sign on both sides, no mirroring (source l/r curves are
   near-identical, and both DAZ pectoral local X axes point the same world
   way, +X-ish).

## Fixed driver

```gdscript
# capture once per skeleton/bone:
var rest_q: Quaternion = skeleton.get_bone_rest(bi).basis.get_rotation_quaternion()
# per frame, deg = DAZ rotation/x degrees from the AC curve:
skeleton.set_bone_pose_rotation(bi, rest_q * Quaternion(Vector3.RIGHT, deg_to_rad(-deg)))
```

Apply to `lPectoral`/`rPectoral` on every Skeleton3D in the GLB (body,
eyelashes, hair — 3 skeletons). Do not drive the zero-weight
`lPectoral(drv)`/`rPectoral(drv)` duplicates. Full reusable implementation:
`shoot_ac_breast_fixed.gd` (`apply_ac_breast()`), spec + curve:
`ac_breast_animation_fixed.json`.

## Evidence

### Bone frames: DAZ source vs GLB

DAZ base figure (`xxxsl-eirie-build/daz-lib/.../Genesis8Female.dsf`),
lPectoral: center_point (3.12, 131.76, −7.45) cm, end_point
(10.76, 135.15, 12.01) cm, orientation (−8.844°, +21.098°, −0.007°),
rotation_order ZYX. That gives DAZ local axes in world space:

| axis | DAZ local (world dir) | GLB local (world dir) |
|---|---|---|
| X | ( 0.933, 0, −0.360) | (−0.933, 0, +0.360) = **−DAZ X** |
| Y | (−0.055, 0.988, −0.143) up-ish | ( 0.356, 0.154, 0.922) = DAZ Z |
| Z | ( 0.356, 0.154, 0.922) forward (= center→end) | (−0.055, 0.988, −0.143) = DAZ Y |

(rPectoral mirrored in X/Z signs the same way.) World frames are identical
between DAZ and the GLB: +Y up, +Z front, +X figure-left; DAZ center_point
(0.0312, 1.3176, −0.0745) m is exactly the GLB pectoral pivot on the
unmorphed skeletons, and Godot's imported rest quaternion / global bone
origin match the GLB node values (shoot log `BONE ...` lines), so no
importer axis flip is hiding anywhere. Conclusion: DAZ rotation/x (+deg
about DAZ local X) = rotation about GLB local −X by +deg = about GLB local
+X by −deg, composed on rest.

Direct check in DAZ terms: breast centroid sits ~( +0.084, −0.039, +0.241) m
from the lPectoral pivot (forward and below). Positive rotation about DAZ
local X (0.933, 0, −0.360) moves it with velocity axis×offset, whose Y
component is negative — positive degrees drop the breast. ✓

### Numeric centroid displacement (Eirie tpl_body_eirie + tpl_face_nanami = 1)

Torso verts with pectoral weight > 0.3 (208/side, mean weight 0.72),
full skinning math on the pilot GLB, displacement vs rest in mm
(dx lateral, dy up, dz front):

| driver | deg | lPectoral dx/dy/dz | rPectoral dx/dy/dz |
|---|---|---|---|
| OLD bare X(deg) | 0 | −60 / **+215** / **−240** | +46 / **+198** / **−223** |
| OLD bare X(deg) | +8.55 | −60 / +222 / −212 | +46 / +203 / −195 |
| OLD bare X(deg) | −9.31 | −60 / +203 / −269 | +46 / +189 / −252 |
| rest·X(+deg) (wrong sign) | +8.55 | +1 / +29 / +2 (lift) | 0 / +28 / 0 |
| **FIXED rest·X(−deg)** | **+8.55** | **−2 / −28 / −6 (drop)** | **+2 / −28 / −4** |
| **FIXED rest·X(−deg)** | **−9.31** | **+1 / +31 / +2 (lift)** | **0 / +31 / 0** |
| X(deg)·rest (parent-space) | +8.55 | 0 / −27 / −6 | 0 / −26 / −4 |
| rest·Y(+deg) | +8.55 | +8 / 0 / −3 (sideways, small) | +6 / +2 / +2 |
| rest·Z(+deg) | +8.55 | +25 / 0 / −11 (sideways sway) | +27 / −1 / +6 |

Fixed driver: ~28 mm drop at peak+, ~31 mm lift at peak−, lateral ≤2.4 mm —
clean vertical motion. Cross-checked against rotating the centroid offset
directly about the DAZ local X axis (unweighted dy −37.5/+41.8 mm × mean
skin weight 0.72 ≈ the table). Rest skinned positions reproduce the morphed
mesh to <1e-6 m, so the skinning math is sound.

## Proof (re-shot in Godot 4.7.2, in-engine)

- `ac_breast_animation_fixed_proof.mp4` — 700×1050, 24 fps, 14 s:
  FRONT closeup 2 cycles, then SIDE closeup 2 cycles; one cycle = 3.5 s
  (84 frames, full 31-pt TCB/Catmull-Rom spline, not the old 13-pt linear
  subset). One cycle per view was rendered and looped twice in the encode
  (identical cycles; rendering was ~5 s/frame under lane contention).
  Eirie dials tpl_body_eirie + tpl_face_nanami = 1, hair tinted red
  (2 hair surfaces; old proof's untinted blonde defect fixed).
- `still_rest_{front,side}.png`, `still_peak_plus_drop_{front,side}.png`
  (+8.55°), `still_peak_minus_lift_{front,side}.png` (−9.31°), and
  `side_by_side_rest_peakplus_peakminus.png` composite.
- `extract_t*.png` — frames pulled back out of the finished mp4 at rest /
  peak+ (t=0.458) / peak− (t=0.917) front and side peaks (t=7.458/7.917).

Eye-check (stills + extracted mp4 frames vs rest): peak+ breasts clearly
**drop** and elongate downward front and side; peak− clearly **lift**;
no sideways/inward collapse, no through-chest clipping. Red hair present.

Encode (after running the shoot script, frames in `frames/`):
front segment f_0000–0083 and side f_0084–0167 at 24 fps with drawtext
labels, each concatenated twice. Rendered frame PNGs were deleted after
encode to save disk; `shoot_ac_breast_fixed.gd` regenerates them
(optional user arg = resume start frame).

## Defects / notes

- Pectoral-bone rotation only, as in the source pack — no soft-body
  follow-through; at peak− the breast top flattens slightly where weights
  blend to chest (inherent to the source method, same in DAZ).
- Side view: near arm partly occludes the breast profile; motion still
  readable. Front view is the clearest judge.
- Hair tint is a flat red albedo multiply on the blonde texture (proof
  only; creator hair-colour dials are the real route).
- The same bare-quaternion bug pattern will break ANY bone driven this way
  (creator pose dials, physics bones): always compose on `get_bone_rest()`.
  Worth grepping other shoot/driver scripts for `set_bone_pose_rotation`
  with a bare delta quaternion.
- Not pushed to GitHub — parent lands. A copy of the shoot script also sits
  in `xxxsl-game/siren_league_game/shoot_ac_breast_fixed.gd` (needed as
  res:// to run); identical to the one here.
