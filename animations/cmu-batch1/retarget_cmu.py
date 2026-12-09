#!/usr/bin/env python3
"""
XXXSL CMU batch-1 retarget — CMU MoCap BVH (cgspeed conversion) onto the
Quaternius Superhero Female canonical base.

Same method and same exporter-trap fixes as the proven pilot
(pilot/retarget_pilot.py), generalised:
  * Source rig: CMU/cgspeed MotionBuilder BVH skeleton (31 bones).
  * World-space delta retargeting:
        W_tgt(t) = W_tgt_rest . (W_src_rest^-1 . W_src(t))
    pelvis translation deltas scaled by the leg-length ratio.
  * Two-phase bake (sample everything, then write keys with NO depsgraph
    updates in between) — pilot trap, do not regress.
  * Export: official glTF exporter, ACTIONS mode, only the baked action in
    the file (purge the rest), export_optimize_animation_size=False,
    pose_position='POSE' at export time — pilot traps, do not regress.
  * Originals READ-ONLY: the base .glb and the .bvh are only ever read.
  * Output resampled to 30 fps (BVH is 120 fps); leading/trailing frames
    that sit exactly at rest (calibration/T-pose frames in the cgspeed
    conversion) are trimmed, max 10 output samples per end, and the trim
    is recorded in the result JSON.
  * Target bones with no CMU counterpart (root, finger segments 02/03,
    middle/ring/pinky chains, leaf bones) stay at rest — preserved.

Run:
  blender -b --factory-startup -noaudio --python retarget_cmu.py -- \
      --base base.glb --bvh clip.bvh --out out.glb --json result.json \
      --clipid 02_01 --category walk
"""
import bpy, json, math, os, re, sys
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index("--") + 1:]
def arg(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default
BASE   = arg("--base")
BVH    = arg("--bvh")
OUT    = arg("--out")
JSON   = arg("--json")
CLIPID = arg("--clipid", os.path.splitext(os.path.basename(BVH))[0])
CAT    = arg("--category", "")
OUT_FPS = 30
MAXKEYS = 480

result = {"clip": CLIPID, "category": CAT, "bvh": BVH, "out": OUT,
          "status": "started"}

def fail(msg):
    result["status"] = "failed"
    result["reason"] = msg
    with open(JSON, "w") as f:
        json.dump(result, f, indent=1)
    print("CMU-RETARGET FAIL:", msg)
    sys.exit(3)

# ---------------------------------------------------------------- mapping
# CMU/cgspeed MotionBuilder BVH -> canonical Quaternius (UE-style) names.
MAP = {
    "Hips": "pelvis",
    "LowerBack": "spine_01",
    "Spine": "spine_02",
    "Spine1": "spine_03",
    "Neck": "neck_01",
    "Head": "Head",
    "LeftShoulder": "clavicle_l", "RightShoulder": "clavicle_r",
    "LeftArm": "upperarm_l",     "RightArm": "upperarm_r",
    "LeftForeArm": "lowerarm_l", "RightForeArm": "lowerarm_r",
    "LeftHand": "hand_l",        "RightHand": "hand_r",
    "LeftHandIndex1": "index_01_l", "RightHandIndex1": "index_01_r",
    "LThumb": "thumb_01_l",      "RThumb": "thumb_01_r",
    "LeftUpLeg": "thigh_l",      "RightUpLeg": "thigh_r",
    "LeftLeg": "calf_l",         "RightLeg": "calf_r",
    "LeftFoot": "foot_l",        "RightFoot": "foot_r",
    "LeftToeBase": "ball_l",     "RightToeBase": "ball_r",
}
# Source bones intentionally unmapped (zero-offset structural joints):
# LHipJoint, RHipJoint, Neck1, LeftFingerBase, RightFingerBase.
TRANSLATION_BONES = {"pelvis"}

def clean_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def import_gltf(path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    return [o for o in bpy.data.objects if o not in before]

def find_armature(objs):
    for o in objs:
        if o.type == 'ARMATURE':
            return o
    return None

# ---------------------------------------------------------------- base
clean_scene()
tgt_objs = import_gltf(BASE)
TGT = find_armature(tgt_objs)
if TGT is None:
    fail("no armature in base glb")
tgt_meshes = [o for o in tgt_objs if o.type == 'MESH']
baseline_bones = [b.name for b in TGT.data.bones]
result["base_bone_count"] = len(baseline_bones)

def bone_len(arm, name):
    return arm.data.bones[name].length
tgt_leg = bone_len(TGT, "thigh_l") + bone_len(TGT, "calf_l")

# ---------------------------------------------------------------- source
before = set(bpy.data.objects)
bpy.ops.import_anim.bvh(filepath=BVH, axis_forward='-Z', axis_up='Y',
                        use_fps_scale=False, update_scene_fps=False)
src_objs = [o for o in bpy.data.objects if o not in before]
SRC = find_armature(src_objs)
if SRC is None:
    fail("no armature after BVH import")
if not (SRC.animation_data and SRC.animation_data.action):
    fail("BVH import produced no action")
action = SRC.animation_data.action
f_start, f_end = int(action.frame_range[0]), int(action.frame_range[1])
result["src_frames"] = [f_start, f_end]
result["src_frame_count"] = f_end - f_start + 1
# The cgspeed conversion prepends ONE calibration T-pose frame at the
# clip's start position (verified in the raw BVH channels: frame 1 max
# joint rotation ~21 deg vs 87-177 deg from frame 2 on, root position
# identical). Always drop it; the rest-energy trim below cannot catch
# it because the calibration pose's legs differ from the offset rest.
result["calibration_frame_dropped"] = f_start
f_start += 1

missing = [(s, t) for s, t in MAP.items()
           if s not in SRC.pose.bones or t not in TGT.pose.bones]
if missing:
    fail(f"mapping pairs missing on a rig: {missing}")
result["mapped_pairs"] = len(MAP)

src_leg = bone_len(SRC, "LeftUpLeg") + bone_len(SRC, "LeftLeg")
trans_scale = tgt_leg / src_leg if src_leg else 1.0
result["translation_scale_leg_ratio"] = round(trans_scale, 5)

# input fps from the BVH header itself (cgspeed = 120 fps, Frame Time .0083333)
fps_in = 120.0
try:
    with open(BVH, "r", errors="replace") as f:
        head = f.read(200000)
    m = re.search(r"Frame Time:\s*([0-9.]+)", head)
    if m:
        fps_in = 1.0 / float(m.group(1))
except Exception:
    pass
result["src_fps"] = round(fps_in, 3)
stride = max(1, int(round(fps_in / OUT_FPS)))
n_out_est = (f_end - f_start) // stride + 1
if n_out_est > MAXKEYS:
    stride = max(stride, int(math.ceil((f_end - f_start + 1) / MAXKEYS)))
result["stride"] = stride

# ---------------------------------------------------------------- rest poses
# NOTE (found in batch-1 debugging): reading pose-bone matrices after
# clearing the BVH action does NOT relax the pose in background mode —
# the pose stays frozen at the last evaluated frame, which silently
# poisons src_rest and explodes the retarget. The deterministic rest is
# the edit-bone matrix_local (armature space), so use it for BOTH rigs.
scene = bpy.context.scene
src_rest = {s: (SRC.matrix_world @ SRC.data.bones[s].matrix_local).copy()
            for s in MAP}
tgt_rest = {t: (TGT.matrix_world @ TGT.data.bones[t].matrix_local).copy()
            for t in MAP.values()}
# rest world quaternions + constant rest-relative transforms per target bone
src_rest_q = {s: src_rest[s].to_quaternion() for s in MAP}
tgt_rest_q = {t: tgt_rest[t].to_quaternion() for t in MAP.values()}
tgt_rest_all = {b.name: (TGT.matrix_world @ b.matrix_local).copy()
                for b in TGT.data.bones}
rel_rest = {}   # target bone -> rest world matrix relative to its parent
for t in MAP.values():
    b = TGT.data.bones[t]
    if b.parent:
        rel_rest[t] = tgt_rest_all[b.parent.name].inverted() @ tgt_rest[t]
    else:
        rel_rest[t] = tgt_rest[t].copy()

# ---------------------------------------------------------------- phase 1: sample
for pb in TGT.pose.bones:
    pb.rotation_mode = 'QUATERNION'
ordered = sorted(MAP.items(), key=lambda kv: len(
    [a for a in TGT.data.bones[kv[1]].parent_recursive]))
tgt_world_inv = TGT.matrix_world.inverted()

sample_frames = list(range(f_start, f_end + 1, stride))
if sample_frames[-1] != f_end:
    sample_frames.append(f_end)
samples = []       # per sample: (q_des dict, src hips world translation)
energies = []      # summed rotation delta vs rest, radians
for frame in sample_frames:
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    # -- desired world rotations: q_des = (q_src * q_src_rest^-1) * q_tgt_rest
    q_des = {}
    energy = 0.0
    hips_t = None
    for s_name, t_name in MAP.items():
        w_src = SRC.matrix_world @ SRC.pose.bones[s_name].matrix
        if t_name in TRANSLATION_BONES:
            hips_t = w_src.translation.copy()
        q_delta = w_src.to_quaternion() @ src_rest_q[s_name].inverted()
        energy += abs(q_delta.angle)
        q_des[t_name] = q_delta @ tgt_rest_q[t_name]
    energies.append(energy)
    samples.append((q_des, hips_t))

# trim leading/trailing samples sitting (near-)exactly at rest = the
# calibration/T-pose frames the cgspeed conversion prepends/appends.
REST_EPS = 0.02  # radians summed over all 26 mapped bones (~0.04 deg/bone)
lo = 0
while lo < min(10, len(samples) - 1) and energies[lo] < REST_EPS:
    lo += 1
hi = len(samples)
while (len(samples) - hi) < 10 and hi - lo > 1 and energies[hi - 1] < REST_EPS:
    hi -= 1
result["trimmed_head_samples"] = lo
result["trimmed_tail_samples"] = len(samples) - hi
samples = samples[lo:hi]
n_keys = len(samples)
result["out_keys"] = n_keys
if n_keys < 2:
    fail("clip has fewer than 2 non-rest samples after trim")

# -- build desired world matrices per kept sample and convert to basis.
# Pelvis translation anchoring (two batch-1 debugging findings):
#  * a BVH root bone's rest matrix sits at the ORIGIN (its standing
#    height lives in the motion channels), so deltas measured from the
#    BVH rest double-count the hips height (pelvis exported at 1.92 m).
#  * anchoring Z to the first frame is also wrong for clips that start
#    on the floor (get-up/fall): the first frame is lying, not standing.
# Solution: X/Y are relative to the first kept sample; Z is relative to
# the clip's STANDING hips height, estimated as the 85th percentile of
# the source hips Z over the clip (standing dominates most clips; jump
# apexes are brief). Result: standing frames land on the target's rest
# pelvis height, floor frames land on the floor.
hips_ref = samples[0][1]
z_sorted = sorted(s[1].z for s in samples)
z_ref = z_sorted[int(0.85 * (len(z_sorted) - 1))]
result["hips_z_ref_src_units"] = round(z_ref, 3)
frames_data = []
for q_des, hips_t in samples:
    des_world = {}
    for s_name, t_name in ordered:
        bone = TGT.data.bones[t_name]
        if t_name in TRANSLATION_BONES:
            rt = tgt_rest[t_name].translation
            loc = Vector((rt.x + (hips_t.x - hips_ref.x) * trans_scale,
                          rt.y + (hips_t.y - hips_ref.y) * trans_scale,
                          rt.z + (hips_t.z - z_ref) * trans_scale))
            des_world[t_name] = Matrix.LocRotScale(loc, q_des[t_name],
                                                   Vector((1, 1, 1)))
        else:
            parent = bone.parent
            if parent is not None and parent.name in des_world:
                A = des_world[parent.name] @ rel_rest[t_name]
            elif parent is not None:
                A = tgt_rest_all[parent.name] @ rel_rest[t_name]
            else:
                A = tgt_rest[t_name]
            rot_fix = A.to_quaternion().inverted() @ q_des[t_name]
            basis_rot = Matrix.LocRotScale(Vector((0, 0, 0)), rot_fix,
                                           Vector((1, 1, 1)))
            des_world[t_name] = A @ basis_rot
    arm_pose = {t: tgt_world_inv @ des_world[t] for t in des_world}
    basis = {}
    for t_name in arm_pose:
        bone = TGT.data.bones[t_name]
        if bone.parent and bone.parent.name in arm_pose:
            parent_rel = bone.parent.matrix_local.inverted() @ bone.matrix_local
            basis[t_name] = (arm_pose[bone.parent.name] @ parent_rel).inverted() @ arm_pose[t_name]
        elif bone.parent:
            parent_rel = bone.parent.matrix_local.inverted() @ bone.matrix_local
            basis[t_name] = (bone.parent.matrix_local @ parent_rel).inverted() @ arm_pose[t_name]
        else:
            basis[t_name] = bone.matrix_local.inverted() @ arm_pose[t_name]
    frames_data.append(basis)

# ---------------------------------------------------------------- phase 2: write keys
# NO view_layer.update() in this phase (pilot trap).
new_action = bpy.data.actions.new(f"CMU_{CLIPID}_on_QuaterniusFemale")
TGT.animation_data_create()
TGT.animation_data.action = new_action
for i, basis in enumerate(frames_data):
    for t_name, mat in basis.items():
        tpb = TGT.pose.bones[t_name]
        tpb.matrix_basis = mat
        tpb.keyframe_insert("rotation_quaternion", frame=i)
        tpb.keyframe_insert("location", frame=i)

# ---------------------------------------------------------------- sanity (in-Blender)
scene.render.fps = OUT_FPS
scene.frame_start, scene.frame_end = 0, n_keys - 1
pelvis_rest_z = tgt_rest["pelvis"].translation.z
max_radius = 0.0
min_pelvis_z = 1e9
max_pelvis_z = -1e9
for i in sorted(set([0, n_keys // 4, n_keys // 2, (3 * n_keys) // 4, n_keys - 1])):
    scene.frame_set(i)
    bpy.context.view_layer.update()
    pw = TGT.matrix_world @ TGT.pose.bones["pelvis"].matrix
    pz = pw.translation.z
    min_pelvis_z = min(min_pelvis_z, pz)
    max_pelvis_z = max(max_pelvis_z, pz)
    for t_name in MAP.values():
        w = TGT.matrix_world @ TGT.pose.bones[t_name].matrix
        v = w.translation
        if not all(math.isfinite(c) for c in v):
            fail(f"non-finite bone position at output frame {i} ({t_name})")
        d = (v - pw.translation).length
        max_radius = max(max_radius, d)
result["sanity"] = {"max_joint_radius_from_pelvis_m": round(max_radius, 3),
                    "min_pelvis_z_m": round(min_pelvis_z, 3),
                    "max_pelvis_z_m": round(max_pelvis_z, 3),
                    "pelvis_rest_z_m": round(pelvis_rest_z, 3)}
if max_radius > 3.0:
    fail(f"exploded pose suspected: joint radius {max_radius:.2f} m from pelvis")
if min_pelvis_z < -0.05:
    fail(f"pelvis below floor: min z {min_pelvis_z:.3f} m")
max_pelvis_z = result["sanity"].get("max_pelvis_z_m", 0)
if max_pelvis_z > pelvis_rest_z + 1.0:
    fail(f"pelvis implausibly high: max z {max_pelvis_z:.3f} m (rest {pelvis_rest_z:.3f})")

# ---------------------------------------------------------------- export
for o in src_objs:
    bpy.data.objects.remove(o, do_unlink=True)
for a in list(bpy.data.actions):
    if a != new_action:
        bpy.data.actions.remove(a)
bpy.ops.object.select_all(action='DESELECT')
TGT.select_set(True)
for m in tgt_meshes:
    m.select_set(True)
bpy.context.view_layer.objects.active = TGT
scene.frame_set(0)
TGT.data.pose_position = 'POSE'
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB',
                          use_selection=True, export_animations=True,
                          export_animation_mode='ACTIONS',
                          export_optimize_animation_size=False,
                          export_apply=False)
result["status"] = "exported"
result["out_size"] = os.path.getsize(OUT)
with open(JSON, "w") as f:
    json.dump(result, f, indent=1)
print("CMU EXPORT DONE:", OUT, "keys:", n_keys)
