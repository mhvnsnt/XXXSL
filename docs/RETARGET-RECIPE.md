# Standard retarget recipe — joint-connected FK (Dec 11, 2026)

Jay's verdict Dec 11 17:58 CST: paired clinch proof perfect; Lucia CMU
punch/kick/fall/getup wobbly like Mister Elastic. This doc is the fix and
the standard every retarget lane uses from now on.

## Why it stretched (measured)

Worker-C (and the movement pilot it copied) set every mapped bone with
`set_bone_global_pose_override` using **origin = the bone's rest origin**,
changing only rotation. Joints never followed their parents: the upper arm
rotated around the shoulder, but the forearm stayed pinned at the rest
elbow, the hand at the rest wrist, the shin at the rest knee. The mesh,
weighted between bones, stretched across the growing gap — elastic wobble.

Measured joint gap (where the parent's rotation puts the joint vs where
the child bone actually sat), sampled every frame of each clip window:

| Clip | Old method max gap | Fixed method |
|---|---|---|
| Punch | 0.508 m | 0.0 m |
| Kick | 1.254 m | 0.0 m |
| Fall | 1.205 m | 0.0 m |
| Getup | 1.524 m | 0.0 m |

Segment-length deviation from Lucia's rest lengths, fixed method: 0.0 m.
The clinch proof looked right because it placed every bone origin at its
real joint position from the GrappleMap frame — the chain stayed connected.

Second fault in the same code: pelvis travel was taken from
`delta.origin` with axes remapped `(x, z, -y)`. Pelvis travel is simply
pose origin minus rest origin, same axes (both Godot y-up), scaled by the
pelvis-height ratio (Lucia 1.070 m / source 0.932 m = 1.148).

## The recipe (clinch principle + own bone lengths)

1. Map bones by role (22 core bones Lucia proof; same map all girls).
2. Desired global rotation per bone =
   source global rotation delta from source rest × girl's rest rotation.
   Never copy local Euler angles; never raw rotation copy.
3. Soft joint limits applied to the desired rotation (free zone, rising
   resistance, hard cap only in injury state — movement-fix rule).
4. **Origins reconstructed down the chain, parent first:**
   `origin = parent_origin + parent_rotation × (parent_rest⁻¹ × (rest_origin − parent_rest_origin))`.
   This preserves the girl's own segment lengths exactly and keeps every
   joint connected. Pelvis origin = rest + scaled source pelvis travel.
5. Blend clips by slerping desired rotations + lerping pelvis origin,
   then rebuild origins (never blend origins bone-by-bone).
6. Ground clamp on feet/toes; camera follows pelvis travel for proof.
7. Verify every proof with numbers: max joint gap and max segment-length
   deviation printed by the harness; both must read 0.0 (float noise).
   Frame-audit the MP4 (no frozen frames), look at contact sheet.

Reference implementation: `wobbly-rig-fix/project/main.gd`
(`pose_at` + `apply_pose`, measure mode `-- measure`).

## Proof

`lucia_cmu_fixed.mp4` — punch/kick/fall/getup, 345 frames @30 fps,
11.5 s, H.264, bright, skin textured from her real refetch textures
(Face/Torso/Arms/Legs-C.jpg assigned in harness; source GLB skin
materials carry no texture — source fix still owed), getup window
2.0–6.0 s of source clip + settle to rest = clean standing finish.
Frame audit: mean diff 2.182, min 0.276, 0 frozen frames.

Known remaining flaws, named: hair/cloth textures broken in source GLB
(colored in harness only), fall window is a stumble not a ground fall,
feet can float slightly (no two-bone foot IK yet), fingers/face still.
