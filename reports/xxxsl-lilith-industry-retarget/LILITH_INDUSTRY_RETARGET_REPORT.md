# Lilith arms — industry-route retarget, no hand-tooling (2026-12-15)

User verdict addressed: hand-tooled angle fixes made it worse, S-curve
zigzag elbows displaced backwards, same thing sent over and over.

## Diagnosis (measured, side by side against source files)
- The UAL `Idle_Loop` clip itself is authored with bent elbows:
  source mannequin idle elbow bend 33deg L / 44deg R, elbow 7.7–10.2cm
  off the shoulder→hand line. Dani's baked idle is the same angles
  (33/32deg) — her thicker arms hide it, Lilith's thin arms show it.
- Previous bake sourced clips already baked onto Eirie/Genesis
  (wide-hip arm pose) instead of the original UAL mannequin rig.
- Raw node frames differ by roll between the DEF rig and Lilith's rig:
  naive pose-space alignment mirrors arm direction (measured, rejected);
  world-delta transfer from the T-pose mannequin rotates her A-pose arms
  across her body (measured, rejected). Both wrong routes documented in
  `measure.py` / `compare_methods.py`, not shipped.

## Method (industry standard, zero hand-tuned angles)
- Source: ORIGINAL Quaternius UAL mannequin (`DEF-*` rig) clips
  `Idle_Loop`, `Walk_Loop`, `Walk_Formal_Loop` as authored.
- Direction+twist chain retarget (Rokoko / Unreal IK Retargeter
  principle): desired bone direction = source animated bone direction in
  character space; source twist about the bone axis transferred;
  minimal rotation from target rest direction. Frames built from
  skeleton geometry, not node axes. 52 source bones → 62 Lilith bones,
  parallel `.bend` deform helpers driven with the primary bone,
  `arm_parent` follows chest, hip translation scaled by leg ratio 1.241.
  No bones stripped. Script: `retarget_industry.py`.
- Arm chains (42 bones: clavicle/upper/forearm/hand/fingers, both
  sides) merged onto the proven body bake (`merge_arms.py`) so torso,
  fitted 2K26 outfit and wings keep their proven pose; arm world
  orientations are exactly the retarget output. `Walk_Formal_Loop`
  appended as a full extra clip (authored arm hang straighter:
  avg elbow bend 26deg vs Walk_Loop 36deg on source), hip height
  aligned to proven Walk_Loop sole height (-0.06m).
- Result GLB: `godot-proof/models/lilith_anim.glb` 52,702,288 B
  SHA-256 `c52a459b2c1c8170b8ae10532737ad9bfd5216a7d6ec593bf014d3447f1b3e15`
  Clips: Idle_Loop, Walk_Loop (new arms on proven body),
  Walk_Formal_Loop (full new bake).

## Measured result (FK on written GLB, idle t=0)
- ua L (0.38,-0.90,-0.22) fa L (0.17,-0.94,0.30) bend 33deg — exactly
  the source mannequin's authored directions, elbow in line with the
  clip, not displaced backwards beyond it.
- Old bake idle ua L (0.43,-0.89,-0.15): elbow kicked further out.
- Walk_Formal bend 30/23deg at t=0, elbow 5.5–7.0cm off line.

## Proof (Godot 4.7.2 in-engine, inspected by eye)
- Video idle → Walk_Loop (all three, Lilith with new retargeted arms) → idle:
  `videos/lilith-industry-retarget.mp4`
- Front close `captures/ind-elbow-front-close.png`: arms hang natural,
  slight authored bend, no S zigzag.
- Side close `captures/ind-elbow-side-close.png`: arm one straight
  natural line, elbow not displaced backwards.
- Lineup `captures/ind-lineup-26-idle.png`.
- Grounding: idle stance sole 0.004m, idle_viol=0/450. Walk gate
  walk_viol=24, min_stance=-0.029 (pre-existing toe-off sole dip in the
  proven body bake, same defect class as prior lanes' walk_viol=8;
  body/legs untouched by this lane, not hidden). Dani/Eirie gate PASS.
- Video SHA-256 `b5853e3750cb6c05ebc37f3537539aeb08fb75b34511948f9b50ea7043805814`.

## Honest remaining
- Idle elbow bend is the clip's authored pose (33/44deg); a straighter
  idle needs a different source clip (real mocap / 2K26 idle), not
  angle tweaks. Walk_Formal is the straighter-arm walk now in her GLB.
- Walk_Formal_Loop grounding gate FAILS as-is (walk_viol=56/450,
  stance sole >0.04m in toe-off phases, min_stance=-0.045) even after
  hip-height alignment; it needs per-clip grounding shift at spawn
  before use. Proof video therefore walks Walk_Loop.
- Parent lands GLB over spawn-wiring `lilith_anim`, re-checks hub/match.
- No repo push from this lane.
