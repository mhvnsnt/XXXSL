# NATURAL MOTION — making the girls move like people, not dolls

Boss's order, 2026-12-04: the girls fight stiff — joints bending
unnaturally, parts crunched and folded, no jiggle, no breathing, no
secondary motion. Rule: do NOT hand-build this from scratch — find the
industry-standard free / open-source systems, pull them in, wire them up.

This doc is the record: what the research found, what was pulled, what
was wired, and what is deliberately left as a named next step.

## What the top free / open-source world uses (research findings)

- **Spring bones are THE standard for secondary motion** (hair, tails,
  cloth, soft tissue). The VRM Consortium publishes the spring-bone
  model — per-chain stiffness, drag, gravity, hit radius, sphere/capsule
  colliders, verlet integration — under the **MIT license**, and every
  VRM runtime (UniVRM, three-vrm, VRoid) moves chains with the same step.
- **Godot's engine now ships that exact system built in.**
  `SpringBoneSimulator3D` (a `SkeletonModifier3D`) was ported into the
  engine from **V-Sekai's godot-vrm** (MIT) by TokageItLab, reproducing
  the VRM Consortium's logic (MIT). Godot itself is MIT. Our project
  runs Godot 4.7, so the top-tier system was already on the machine —
  and FighterModel was *already using it* for the stock fighters' hair
  pieces and cloth tails. The girls' own bones just weren't enrolled.
- **The rest of the engine's built-in modifier stack** (all MIT, all in
  4.7 already): `LookAtModifier3D` (head/eye aiming with angle limits),
  `BoneConstraint3D` family (Aim / Copy / Convert transform), and the
  4.6 IK stack — `TwoBoneIK3D`, `FABRIK3D`, `CCDIK3D`, `JacobianIK3D`,
  `SplineIK3D` — with `JointLimitationCone3D`,
  `LimitAngularVelocityModifier3D` and `BoneTwistDisperser3D` for
  natural joint behaviour. Nothing to download; wiring is the work.
- **Jiggle specifically**: the classic reference is the Source engine's
  jigglebones (per-bone spring with stiffness/damping and angle
  limits); in the Godot/VRM world the same job is done by spring-bone
  chains over the soft-tissue bones, which is what we wired.
- **Ragdoll on hits / knockdowns**: `godot-active-ragdoll` by Danil
  Khmyrov (**MIT**) is already on our shelves — vendored in
  `addons/active_ragdoll/` and cloned in `from_repos/godot-active-ragdoll/`.
  The fighter also already carries a `PhysicalBoneSimulator3D`-based
  path in the engine for full physical bones. See "named next steps".
- **Breathing / idle life**: no library needed or used anywhere in the
  industry for this — it is a small procedural layer (chest rise,
  shoulder share, head counter-tilt, rate/depth driven by exertion) in
  every engine's character stack. Ours follows that pattern and is the
  one piece written for this project (see below); it is ~40 lines of
  the layer, not a system we invented wholesale.

What was NOT pulled, and why: the **godot-vrm addon itself** — its
spring-bone runtime is the very code the engine port superseded, so
installing it would duplicate the built-in. Unity/Unreal packages
(Dynamic Bone, VRChat PhysBones) are the same algorithms in the wrong
engine; the VRM spring step is the portable standard and we run it
natively.

## What was wired — the NaturalMotion layer

`scripts/fighter/natural_motion.gd`, created by FighterModel next to
the retarget bridge and run **after** `RetargetBridge.apply()` each
frame (`show_clip`). It reads the same mapping profile the bridge
uses, never renames or edits bones or clips, and only adjusts the pose
the bridge produced. Division of labour, so the two jobs don't fight:

- **Bridge** (and its polish work): clip translation, tail / hair /
  cloth spring chains, rest-pose compensation.
- **This layer**: breathing, joint limits, soft-tissue jiggle.

### Breathing
Procedural micro-rotation about the body's right axis: spine_03 takes
most of the rise (share 0.65), spine_02 less (0.35), clavicles a
shoulder share (0.3), neck a small negative share so the head stays
calm. Max chest rise ≈ 3.4° at full depth. Rate ≈ 13 breaths/min at
rest, rising to ≈ 37/min at full exertion; depth shallows as rate
rises. Exertion is estimated from the pelvis' own motion — sustained
speed builds it, a sudden stop (a hit landing, a knockdown) spikes it
and triggers a ~1 s gasp (one deeper breath) before settling.

### Joint limits (the retarget-cleanup pass)
- **Knees and elbows — pole-vector clamps.** From the rest pose the
  layer computes each hinge's pole (knees bend backward, elbows
  forward; forward is measured from the feet, which point forward at
  rest on every rig family we ship). Each frame the bend is measured
  as a signed angle about that pole; anything past the limit
  (knees ≈ 140°, elbows ≈ 149°) or onto the wrong side is rebuilt on
  the natural side. This is what stops the backwards knees, folded
  elbows and crunched limbs.
- **Neck, head, spine segments — max-angle-from-rest clamps**
  (neck 57°, head 69°, spine segments 49° each), the same trick the
  existing `HairLimit` modifier uses for spring bones. Blunt, rig-proof,
  and only trims the extremes.

### Jiggle (soft tissue)
Every bone the profile classes `sway`, plus unmapped bones whose
names say breast / pectoral / butt / glute, is enrolled as a chain in
a `SpringBoneSimulator3D` named **BodySprings** on the girl's own
skeleton (stiffness 2.4, drag 0.4, gravity 0.5, radius 0.05 — soft
tissue settings, looser than hair). Because the simulator is a
SkeletonModifier running on the pose stream, hits and knockdowns feed
it automatically: a sudden pose change IS an impulse to a verlet
chain. Laura's `DEF-breast.L/R` and Karlach's `pectoral.L/R` are the
proof pair; the enrolment is generic across all 24 profiles.

### Wiring / staging with the bridge job
- `patch_natural_motion.py` (in `/tmp/bridge_work/`, next to the
  bridge job's own patchers) applies the three anchored insertions to
  `fighter_model.gd`: the `_natural` member, the setup call inside
  `_setup_retarget` (only in the branch where the bridge accepted the
  rig — flat/refused rigs never get the layer), and the
  `_natural.apply(delta)` call in `show_clip` between the bridge and
  the feet-above-floor pass. It is idempotent, and its anchors do not
  overlap `patch_fighter_model.py`'s, so `land.sh` and this patch can
  run in any order.
- Found while wiring: the staged `retarget_bridge.gd` carried a
  duplicated `const SPRING_CLASSES` line (a mid-edit artifact) that
  made the whole fighter module fail to parse. One identical line was
  removed in the scratch and real-repo copies; the `/tmp/bridge_work`
  copy was already fixed by the bridge job itself when checked.

## Proof
- `videos/laura_vs_karlach_natural.mp4` — the same seeded Hard-AI bout
  as the bridge video, frame-captured the same way, with the layer on:
  breathing visible in the stance/idle stretches, chest jiggle on hits
  and movement, knees/elbows bending only their natural way.
- `screenshots/natural_*.png` — frames pulled at the moments that show
  each system best.

## Named next steps (researched, not yet wired)
- **Foot planting / ground IK**: `TwoBoneIK3D` on the legs with the
  feet-above-floor pass as the target source — kills the floaty
  footwork the stock engine shows. Engine built-in; a fighter-scene
  change, so it gets its own step.
- **Ragdoll blend on knockdowns**: `godot-active-ragdoll` (MIT, on
  hand) builds a physical skeleton per fighter; the knockdown state
  would blend bridge pose → ragdoll → get-up. The spring layer already
  covers hit *reaction*; full ragdoll is a match-flow change, not a
  pose-layer change, so it is staged separately.
- **Head tracking**: `LookAtModifier3D` so a girl's head/eyes follow
  her opponent between exchanges (the face/gaze system already turns
  the eyes; the neck share is the missing piece).
