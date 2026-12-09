#!/usr/bin/env python3
"""
XXXSL per-girl CMU bake — one CMU BVH clip onto an in-game girl's rig.

Same proven method as cmu-batch1/retarget_cmu.py (which targets the
Quaternius canonical base), generalised to a per-girl target:
  * World-space rotation-delta retargeting:
        q_des(t) = (q_src(t) . q_src_rest^-1) . q_tgt_rest
    composed down the target hierarchy; unmapped parents stay at rest.
  * Rests from edit-bone matrix_local (batch-1 debugging rule).
  * Pelvis translation: X/Y relative to first kept sample, Z relative
    to the clip's standing hips height (85th percentile), scaled by
    the leg-length ratio — the batch-1 anchoring, unchanged.
  * 30 fps resample, calibration frame dropped, rest-energy trim,
    MAXKEYS cap — unchanged from batch 1.
  * Sanity gates unchanged: exploded-radius and pelvis-below-floor
    FAIL the clip (recorded, never loosened).
  * Export: official glTF exporter, ACTIONS mode, only the baked
    action ships, export_optimize_animation_size=False,
    pose_position='POSE' — pilot traps, do not regress.
  * Extra target segments share the neighbouring source delta
    (Lucia-bake rule); originals are READ-ONLY, output is a new file.

Run:
  blender -b --factory-startup -noaudio --python retarget_cmu_girl.py -- \
      --base girl.glb --bvh clip.bvh --out out.glb --json result.json \
      --clipid 02_02 --category walk --girl katarin
"""
import bpy, json, math, os, re, sys
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index("--") + 1:]
def arg(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default
BASE = arg("--base")
BVH = arg("--bvh")
OUT = arg("--out")
JSON = arg("--json")
CLIPID = arg("--clipid", "clip")
CAT = arg("--category", "")
GIRL = arg("--girl")
INPLACE = "--inplace" in argv
OUT_FPS = 30
MAXKEYS = 480

result = {"clip": CLIPID, "category": CAT, "girl": GIRL, "bvh": BVH,
          "out": OUT, "status": "started",
          "inplace": "--inplace" in argv}

def fail(msg):
    result["status"] = "failed"
    result["reason"] = msg
    with open(JSON, "w") as f:
        json.dump(result, f, indent=1)
    print("CMU-GIRL-RETARGET FAIL:", msg)
    sys.exit(3)

# CMU/cgspeed BVH -> girl bones (share lists allowed).
MAPS = {}
m = {
    "Hips": ["DEF-spine"],
    "LowerBack": ["DEF-spine.001"],
    "Spine": ["DEF-spine.002"],
    "Spine1": ["DEF-spine.003", "DEF-spine.004", "DEF-spine.005", "DEF-spine.006"],
    "Neck": ["neck"],
    "Head": ["head"],
    "LeftShoulder": ["DEF-shoulder.L"], "RightShoulder": ["DEF-shoulder.R"],
    "LeftArm": ["DEF-upper_arm.L", "DEF-upper_arm.L.001"],
    "RightArm": ["DEF-upper_arm.R", "DEF-upper_arm.R.001"],
    "LeftForeArm": ["DEF-forearm.L", "DEF-forearm.L.001"],
    "RightForeArm": ["DEF-forearm.R", "DEF-forearm.R.001"],
    "LeftHand": ["DEF-hand.L"], "RightHand": ["DEF-hand.R"],
    "LeftHandIndex1": ["DEF-f_index.01.L"], "RightHandIndex1": ["DEF-f_index.01.R"],
    "LThumb": ["DEF-thumb.01.L"], "RThumb": ["DEF-thumb.01.R"],
    "LeftUpLeg": ["DEF-thigh.L", "DEF-thigh.L.001"],
    "RightUpLeg": ["DEF-thigh.R", "DEF-thigh.R.001"],
    "LeftLeg": ["DEF-shin.L", "DEF-shin.L.001"],
    "RightLeg": ["DEF-shin.R", "DEF-shin.R.001"],
    "LeftFoot": ["DEF-foot.L"], "RightFoot": ["DEF-foot.R"],
    "LeftToeBase": ["DEF-toe.L"], "RightToeBase": ["DEF-toe.R"],
}
MAPS["frieren"] = (m, "DEF-spine", "DEF-thigh.L", "DEF-shin.L",
                   "LeftUpLeg", "LeftLeg")
m = {
    "Hips": ["hip"],
    "LowerBack": ["abdomenLower"],
    "Spine": ["abdomenUpper"],
    "Spine1": ["chestLower", "chestUpper"],
    "Neck": ["neckLower", "neckUpper"],
    "Head": ["head"],
    "LeftShoulder": ["lCollar"], "RightShoulder": ["rCollar"],
    "LeftArm": ["lShldrBend", "lShldrTwist"], "RightArm": ["rShldrBend", "rShldrTwist"],
    "LeftForeArm": ["lForearmBend", "lForearmTwist"],
    "RightForeArm": ["rForearmBend", "rForearmTwist"],
    "LeftHand": ["lHand"], "RightHand": ["rHand"],
    "LeftHandIndex1": ["lIndex1"], "RightHandIndex1": ["rIndex1"],
    "LThumb": ["lThumb1"], "RThumb": ["rThumb1"],
    "LeftUpLeg": ["lThighBend", "leftThighTwist"],
    "RightUpLeg": ["rThighBend", "rightThighTwist"],
    "LeftLeg": ["leftShin"], "RightLeg": ["rightShin"],
    "LeftFoot": ["lFoot", "lMetatarsals"], "RightFoot": ["rFoot", "rMetatarsals"],
    "LeftToeBase": ["lToe"], "RightToeBase": ["rToe"],
}
MAPS["katarin"] = (m, "hip", "lThighBend", "leftShin", "LeftUpLeg", "LeftLeg")
MAP, TRANS_TGT, LEG_A, LEG_B, SRC_LEG_A, SRC_LEG_B = MAPS[GIRL]
SRC_OF = {}
for s, ts in MAP.items():
    for t in ts:
        SRC_OF[t] = s
ALL_TGTS = list(SRC_OF)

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

clean_scene()
tgt_objs = import_gltf(BASE)
TGT = find_armature(tgt_objs)
if TGT is None:
    fail("no armature in target glb")
tgt_meshes = [o for o in tgt_objs if o.type == 'MESH']
result["base_bone_count"] = len(TGT.data.bones)
# Lucia-bake rules, missing in the first girl run (Frieren's connected
# Rigify bones silently ignored keyed pose locations at evaluation ->
# exploded-pose gate tripped at 15.8 m; Katarin's DAZ bones are not
# connected, so she passed): disconnect every bone in the bake copy
# (head/tail unchanged) and set inherit_scale FULL before export.
bpy.context.view_layer.objects.active = TGT
TGT.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
_disc = 0
for eb in TGT.data.edit_bones:
    if eb.use_connect:
        eb.use_connect = False
        _disc += 1
bpy.ops.object.mode_set(mode='OBJECT')
TGT.select_set(False)
result["disconnected_bones"] = _disc
for b in TGT.data.bones:
    b.inherit_scale = 'FULL'

def bone_len(arm, name):
    return arm.data.bones[name].length
tgt_leg = bone_len(TGT, LEG_A) + bone_len(TGT, LEG_B)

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
result["calibration_frame_dropped"] = f_start
f_start += 1

missing = [(s, t) for s, ts in MAP.items() for t in ts
           if s not in SRC.pose.bones or t not in TGT.pose.bones]
if missing:
    fail(f"mapping pairs missing on a rig: {missing}")
result["mapped_pairs"] = len(ALL_TGTS)

src_leg = bone_len(SRC, SRC_LEG_A) + bone_len(SRC, SRC_LEG_B)
trans_scale = tgt_leg / src_leg if src_leg else 1.0
result["translation_scale_leg_ratio"] = round(trans_scale, 5)

fps_in = 120.0
try:
    with open(BVH, "r", errors="replace") as f:
        head = f.read(200000)
    mm = re.search(r"Frame Time:\s*([0-9.]+)", head)
    if mm:
        fps_in = 1.0 / float(mm.group(1))
except Exception:
    pass
result["src_fps"] = round(fps_in, 3)
stride = max(1, int(round(fps_in / OUT_FPS)))
n_out_est = (f_end - f_start) // stride + 1
if n_out_est > MAXKEYS:
    stride = max(stride, int(math.ceil((f_end - f_start + 1) / MAXKEYS)))
result["stride"] = stride

scene = bpy.context.scene
src_rest = {s: (SRC.matrix_world @ SRC.data.bones[s].matrix_local).copy()
            for s in MAP}
tgt_rest = {t: (TGT.matrix_world @ TGT.data.bones[t].matrix_local).copy()
            for t in ALL_TGTS}
src_rest_q = {s: src_rest[s].to_quaternion() for s in MAP}
tgt_rest_q = {t: tgt_rest[t].to_quaternion() for t in ALL_TGTS}
tgt_rest_all = {b.name: (TGT.matrix_world @ b.matrix_local).copy()
                for b in TGT.data.bones}
rel_rest = {}
for t in ALL_TGTS:
    b = TGT.data.bones[t]
    if b.parent:
        rel_rest[t] = tgt_rest_all[b.parent.name].inverted() @ tgt_rest[t]
    else:
        rel_rest[t] = tgt_rest[t].copy()

for pb in TGT.pose.bones:
    pb.rotation_mode = 'QUATERNION'
depth = {}
def get_depth(b):
    if b.name not in depth:
        depth[b.name] = 0 if b.parent is None else get_depth(b.parent) + 1
    return depth[b.name]
ordered = sorted(ALL_TGTS, key=lambda t: get_depth(TGT.data.bones[t]))
tgt_world_inv = TGT.matrix_world.inverted()

sample_frames = list(range(f_start, f_end + 1, stride))
if sample_frames[-1] != f_end:
    sample_frames.append(f_end)
samples = []
energies = []
for frame in sample_frames:
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    q_des = {}
    energy = 0.0
    hips_t = None
    for s_name, tgts in MAP.items():
        w_src = SRC.matrix_world @ SRC.pose.bones[s_name].matrix
        if s_name == "Hips":
            hips_t = w_src.translation.copy()
        q_delta = w_src.to_quaternion() @ src_rest_q[s_name].inverted()
        if s_name == "Hips":
            energy += abs(q_delta.angle) * len(tgts)
        for t_name in tgts:
            q_des[t_name] = q_delta @ tgt_rest_q[t_name]
    # energy over unique source bones (batch-1 semantics)
    e2 = 0.0
    for s_name in MAP:
        w_src = SRC.matrix_world @ SRC.pose.bones[s_name].matrix
        e2 += abs((w_src.to_quaternion() @ src_rest_q[s_name].inverted()).angle)
    energies.append(e2)
    samples.append((q_des, hips_t))

REST_EPS = 0.02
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

hips_ref = samples[0][1]
z_sorted = sorted(s[1].z for s in samples)
z_ref = z_sorted[int(0.85 * (len(z_sorted) - 1))]
result["hips_z_ref_src_units"] = round(z_ref, 3)
frames_data = []
for q_des, hips_t in samples:
    des_world = {}
    for t_name in ordered:
        bone = TGT.data.bones[t_name]
        if t_name == TRANS_TGT:
            rt = tgt_rest[t_name].translation
            if INPLACE:
                # Game convention (Lucia bake): the game root moves the
                # girl; clips are in-place. REQUIRED for disjoint-chain
                # rigs (Frieren): her limb/head DEF chains are not
                # descendants of the pelvis bone, so horizontal pelvis
                # travel tears them away from the body (probe: jaw
                # 17.9 units from pelvis mid-walk). Vertical is kept,
                # scaled — same as the UAL bake.
                loc = Vector((rt.x, rt.y,
                              rt.z + (hips_t.z - z_ref) * trans_scale))
            else:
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

new_action = bpy.data.actions.new(f"CMU_{CLIPID}_on_{GIRL}")
TGT.animation_data_create()
TGT.animation_data.action = new_action
for i, basis in enumerate(frames_data):
    for t_name, mat in basis.items():
        tpb = TGT.pose.bones[t_name]
        tpb.matrix_basis = mat
        tpb.keyframe_insert("rotation_quaternion", frame=i)
        tpb.keyframe_insert("location", frame=i)

scene.render.fps = OUT_FPS
scene.frame_start, scene.frame_end = 0, n_keys - 1
pelvis_rest_z = tgt_rest[TRANS_TGT].translation.z
max_radius = 0.0
min_pelvis_z = 1e9
max_pelvis_z = -1e9
for i in sorted(set([0, n_keys // 4, n_keys // 2, (3 * n_keys) // 4, n_keys - 1])):
    scene.frame_set(i)
    bpy.context.view_layer.update()
    pw = TGT.matrix_world @ TGT.pose.bones[TRANS_TGT].matrix
    pz = pw.translation.z
    min_pelvis_z = min(min_pelvis_z, pz)
    max_pelvis_z = max(max_pelvis_z, pz)
    for t_name in ALL_TGTS:
        w = TGT.matrix_world @ TGT.pose.bones[t_name].matrix
        v = w.translation
        if not all(math.isfinite(c) for c in v):
            fail(f"non-finite bone position at output frame {i} ({t_name})")
        d = (v - pw.translation).length
        max_radius = max(max_radius, d)
# Scale-aware gates: batch-1's absolute thresholds (3.0 m radius,
# +1.0 m pelvis rise, -0.05 m floor) are calibrated to the ~1.7 m
# Quaternius figure. Girl rigs ship at other unit scales (Frieren's
# pelvis rest z is 6.21 units), so the same SEMANTICS are expressed
# relative to rig height H (max-min bone-head z at rest): exploded =
# radius > 1.2 H (batch-1: 3.0/1.7 = 1.76 H — this is STRICTER);
# floor/high checks use the pelvis rest height as the unit.
_rig_zs = [m.translation.z for m in tgt_rest_all.values()]
H = max(_rig_zs) - min(_rig_zs)
result["rig_height_units"] = round(H, 3)
result["sanity"] = {"max_joint_radius_from_pelvis_m": round(max_radius, 3),
                    "min_pelvis_z_m": round(min_pelvis_z, 3),
                    "max_pelvis_z_m": round(max_pelvis_z, 3),
                    "pelvis_rest_z_m": round(pelvis_rest_z, 3)}
if max_radius > 1.2 * H:
    fail(f"exploded pose suspected: joint radius {max_radius:.2f} m from pelvis (rig height {H:.2f})")
if min_pelvis_z < -0.05 * (pelvis_rest_z if pelvis_rest_z else 1.0):
    fail(f"pelvis below floor: min z {min_pelvis_z:.3f} m")
if max_pelvis_z > pelvis_rest_z + 0.6 * H:
    fail(f"pelvis implausibly high: max z {max_pelvis_z:.3f} m (rest {pelvis_rest_z:.3f})")

for o in src_objs:
    bpy.data.objects.remove(o, do_unlink=True)
for a in list(bpy.data.actions):
    if a != new_action:
        bpy.data.actions.remove(a)
bpy.ops.object.select_all(action='DESELECT')
TGT.select_set(True)
for mobj in tgt_meshes:
    mobj.select_set(True)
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
print("CMU-GIRL EXPORT DONE:", OUT, "keys:", n_keys)
