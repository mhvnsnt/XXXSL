# Godot SoftBody3D live route — pilot wired, run owed (Worker C, Dec 11 ~17:13 CST)

Jay's free stack, in game: Godot's **built-in** `SoftBody3D` on belly / breast /
butt proxy volumes, pinned to the girl's bones. $0, no addon, no scratch build —
engine part used as-is (no-scratch law). This is the live-game counterpart to the
Blender Geometry Nodes squish proof in this folder; SquishyFX stays Jay's paid call.

## Status — honest
- **Wired and land-ready:** `godot-softbody/softbody_pilot.gd` + `.tscn` (small
  files, this folder). NOT copied into `landing-clone` yet — other lanes are
  running Godot in that project right now; copying in mid-flight risks their
  import/commit sweep. Install is one `cp` (below).
- **Proof MP4: OWED, not faked.** At build time the machine was loaded
  (load ~9–11, ~1.1 GB RAM available, 4+ Godot + Blender lanes running —
  field-motion, balls, Eirie face capture, Eirie variant build). Running a
  fifth Godot risked OOM/clash for those lanes, so the run waits for a quiet
  window. Exact command below; the script self-checks and prints PASS/FAIL.

## Why this fits the game as-is
- Project `landing-clone/builds/siren_league_game/project.godot` already runs
  **Jolt Physics** (`3d/physics_engine="Jolt Physics"`, Godot 4.7 features).
  Godot docs: soft-body support is "generally more robust in Jolt Physics
  compared to GodotPhysics3D" (docs.godotengine.org/en/stable/tutorials/physics/soft_body.html).
- Godot binary on this box: `~/workspace/xxxsl-work/godot/Godot_v4.7-stable_linux.x86_64`
  (not in PATH — `which godot` finds nothing; use the full path).
- Spring bones already live: `modules/fighter3d/scripts/fighter/natural_motion.gd`
  drives `SpringBoneSimulator3D` over breast/glute bones (stiffness 2.4, drag 0.4,
  gravity 0.5, radius 0.05). SoftBody volumes sit **on top of** that, not instead
  of it: spring bones move the surface, soft volumes give squish volume that
  balls/tackles can actually press into.

## Design (what the pilot does)
- Girl: default `res://models/laura_matsuda.glb` (clean, textured, already in the
  game). Eirie's GLB (77 MB) is not in game `models/` yet — when it lands, pass
  `--girl res://models/<eirie>.glb`, nothing else changes.
- Three **closed** proxy meshes (pressure only works on closed meshes — docs warn
  an open shell with pressure > 0 flies around like a plastic bag):
  breast = horizontal capsule, belly = sphere, butt = horizontal capsule,
  ~14×6 / 16×10 segments. Never soft-body the 16k-vert body mesh itself:
  every vertex simulates → cost + collapse. Proxies are the standard route.
- Placement from the skeleton, not hard-coded heights: bone found by name tokens
  (breast/pectoral/chest/spine_03…, belly/spine_01…, glute/butt/pelvis…),
  facing detected from foot→toe bones (same trick as `natural_motion.gd`),
  `--flip` if a rig faces the other way.
- Pinning: back-hemisphere points (`local z > radius*0.25`, local +Z = toward
  body) pinned via `set_point_pinned(i, true, path)` to a `BoneAttachment3D`
  on that bone. SoftBody is a sibling, **not** a child of the attachment
  (docs: "Do not move the SoftBody3D node under the BoneAttachment3D").
- Layers: soft volumes layer 2, mask 1|2 (floor/ball + each other). When wiring
  into a fighter, add collision exceptions vs her own ragdoll capsules
  (`add_collision_exception_with`) or use the inspector Parent Collision Ignore.
- Excitation in the proof: idle sway (girl bobs/turns slightly) → red ball tossed
  into breast/belly at ~0.75 s → direct impulse on butt+belly at ~2 s.
- Self-check: deformation measured every 30 physics frames
  (`get_point_transform` vs rest verts, NaN = hard fail), final line
  `SOFTBODY_RESULT deform_max=… regions=3/3 PASS|FAIL`, exit code matches.
  Frames saved every 3rd physics frame as PNGs for ffmpeg → MP4.

## Values — from `eirie-checkpoint/physics-values.json`
Source arrays are **unlabeled**: belly `[0.9, 0.6, 1.0, 0.1]`,
breast `[1.4, 0.5, 0.8, 0.07]`, butt `[1.1, 0.55, 0.9, 0.09]`.
Order assumed `[stiffness, drag, gravity, radius]` (matches the spring-bone
value shape in `natural_motion.gd`; radius-last fits the small 4th number).
**Confirm with Batch A before calling these final.** Mapping used:

| region | linear_stiffness = v0/2 | damping = v1×0.05 | pressure = 0.35+v0×0.3 | total_mass = v3×10 |
|---|---|---|---|---|
| breast | 0.70 | 0.025 | 0.77 | 0.7 kg |
| belly  | 0.45 | 0.030 | 0.62 | 1.0 kg |
| butt   | 0.55 | 0.0275 | 0.68 | 0.9 kg |

`simulation_precision = 6` (docs: keep ≥ 5 or it may collapse).
Gravity value (v2) has no SoftBody3D property — it stays a spring-bone input.
Godot 4.7 note: Jolt soft-body mass/stiffness semantics changed in 4.7
(mass now whole-body, stiffness applied differently) — these numbers are
starting points to tune from the proof frames, not gospel.

## Spring-bone hit impulse (tackle / ball contact)
- Soft volumes: `soft.apply_central_impulse(dir * soft.total_mass)` — wired in
  the pilot at frame 120, guarded by `has_method` (API added Godot 4.5).
  Scale by hit strength; direction = hit normal + slight up.
- Spring bones: `SpringBoneSimulator3D` has **no impulse API** — it reacts to
  skeleton motion. A hit excites it by moving the pose: in
  `NaturalMotion.apply()`, add a decaying rotational offset (impulse dir →
  axis, ~0.15 rad peak, exp decay over ~0.3 s) to the sway bones for the hit
  region, or shove the pelvis pose the same way. Do not write bone poses
  after the simulator runs — offset goes in before/with the pose stream,
  simulator adds lag/overshoot on top. Same hit event drives both:
  soft impulse + spring offset, one call site in the tackle/ball-hit code.

## Run it (owed step — quiet window, ONE Godot at a time)
```bash
cd ~/workspace/xxxsl-work/landing-clone/builds/siren_league_game
cp ~/workspace/xxxsl-work/soft-body-lane/godot-softbody/softbody_pilot.gd tests/
cp ~/workspace/xxxsl-work/soft-body-lane/godot-softbody/softbody_pilot.tscn tests/
# fast validation first (no PNGs, ~4 s of sim):
timeout 300 xvfb-run -a -s "-screen 0 1280x800x24" \
  ~/workspace/xxxsl-work/godot/Godot_v4.7-stable_linux.x86_64 \
  --rendering-method gl_compatibility --path . --resolution 960x540 \
  res://tests/softbody_pilot.tscn -- --check-only --frames 180
# proof frames (bright stage, full body, textured girl):
timeout 300 xvfb-run -a -s "-screen 0 1280x800x24" \
  ~/workspace/xxxsl-work/godot/Godot_v4.7-stable_linux.x86_64 \
  --rendering-method gl_compatibility --path . --resolution 960x540 \
  res://tests/softbody_pilot.tscn -- \
  --girl res://models/laura_matsuda.glb \
  --out-dir /tmp/softbody_frames --frames 240
ffmpeg -y -framerate 20 -i /tmp/softbody_frames/f_%04d.png \
  -c:v libx264 -pix_fmt yuv420p \
  ~/workspace/xxxsl-work/soft-body-lane/godot-softbody-proof.mp4
```
Frame audit before Jay sees it: girl textured + full body head-to-toe, volumes
sit ON breast/belly/butt (not floating/inside), ball contact visibly dents a
volume, jiggle settles after, consecutive frames differ (not frozen), no
fold/twist, `SOFTBODY_RESULT … PASS` in the log. If volumes sit on the wrong
side → rerun with `--flip`. If a volume collapses/explodes → raise
`simulation_precision` to 8, halve pressure, re-check. Delete `/tmp/softbody_frames`
after the MP4 is verified (disc hygiene).

## Known risks / next wiring (named, not hidden)
- Pinned-point indices come from `surface_get_arrays` vertex order — standard
  scripted approach, but unproven on this build until the owed run. The
  `pinned=` counts in the log are the first thing to check (expect dozens,
  not 0).
- Proxy volumes are visible colored capsules in the pilot on purpose (proof
  readability). In-game they go invisible-but-simulating or skin-material
  matched; the visible surface stays the skinned mesh + spring bones, with
  baked SquishyFX/GN clips for true mesh squish per move (catalogue route).
- Physics interpolation does not affect soft bodies (docs) — if jiggle looks
  steppy at high fps, raise physics ticks, cost noted.
- Per-girl rollout: region offsets/radii become per-girl config next to her
  spring values; disable sim beyond camera distance (LOD) — 3 volumes ×
  21+ girls is real cost, pilot first, measure, then batch.
- Ragdoll/tackle integration: volumes must not fight active_ragdoll capsules —
  collision exceptions per fighter, tested in the field-motion scene, not here.
