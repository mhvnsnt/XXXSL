# Lilith elbow double-joint fix — 2026-12-15

User verdict on the -18° arms fix: elbow still bends backwards / double-jointed, not fixed. He was right.

## Deeper diagnosis (measured)
- Skeleton/helpers/weights are NOT broken: forearm.bend/forearm.twist helper Y-axes align exactly with the forearm segment in idle/walk; skin weights live only on `.twk` helpers (upper_arm.bend.twk, upper_arm.twist.twk, forearm.bend.twk, forearm.twist.twk, hand.twk) with smooth transitions; body_hide inverse-bind matrices match the anim skeleton (2.8cm root offset only); morphs on/off render identical at the elbow; CPU-skinned arm centroid/radius are smooth and monotonic.
- The previous fix was the defect: -18° about forearm LOCAL X is not the elbow hinge axis (hinge axis cross(fa,ua) sits ~25° off local X). It swung the hand sideways/back — right forearm direction z +0.16 -> -0.13, i.e. backward past the upper-arm line — while leaving the frontal-plane kink untouched (upper arm 27° from vertical, forearm 6°, elbow point kicked outward, thin-arm muscle silhouette = S / double-joint read).

## Fix (from ORIGINAL glb, no bones stripped)
`fix_elbow.py 0.35 3`, per animation key in Idle_Loop + Walk_Loop:
1. Adduct `upper_arm` + `upper_arm.bend` 3° about world Z toward the body.
2. Extend `forearm` + `forearm.bend` about the true hinge axis cross(fa,ua) by 35% of the measured bend angle. Bend direction/sign preserved, never hyperextends; bend helper (parent of the weighted .twk skin bones) gets the same world-space correction as the main bone.
- Idle bend 35.9°/35.3° -> 23.3°/22.9°; walk bend 37°/61° -> 24.1°/39.6° (swing preserved).
- Corrected GLB `godot-proof/models/lilith_anim.glb` SHA-256 `e80f4fa8b383c80728d439090f96aa3dd3d1b05ded4757e7dd36a3e66530cd5f`. Original untouched at `~/workspace/xxxsl-lilith-arms/lilith_anim_orig.glb`.

## Proof (Godot 4.7.2 in-engine, inspected by eye)
- Video idle->walk->idle 15s: `videos/lilith-elbow-fixed.mp4` SHA-256 `67e6ab3e19e01fa2814c02374d37a2daf44e6f427fd639df1b8ff4779928ab89`
- Closeups front/side/side2 + full front: `captures/lilith-elbow-front-close.png`, `captures/lilith-elbow-side-close.png`, `captures/lilith-elbow-side2-close.png`, `captures/lilith-elbow-full-front.png`. Elbows read as one natural joint, hands at thighs, side view shows slight forward bend, no backward kink. Baseline (previous fix) captures kept as `captures/base-*.png` for comparison.
- Grounding gate PASS 450 frames: idle_viol=0 walk_viol=0, stance sole 0.004m. No float regression.
- Note: 3-girl lineup capture OOM-killed twice under parallel-lane memory load; video is Lilith-only. Re-shoot lineup when memory is free.

## Honest remaining
- Parent lands corrected GLB over spawn-wiring `lilith_anim`, re-checks hub/match + lineup. Other library clips baked for Lilith need the same hinge-axis correction (not local-X) when baked.
- No repo push from this lane.
