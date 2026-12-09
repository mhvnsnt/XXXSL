#!/usr/bin/env python3
"""
XXXSL Pilot-1 retarget run — Quaternius UAL -> Quaternius Superhero Female base.

Non-destructive by construction (ANIMATION_UNIVERSAL_RETARGET_SYSTEM.md §1):
  * Originals are READ-ONLY. This script only reads the source .glb / UAL .gltf.
  * Retargeting writes ONE new Action on a copy of the base armature.
  * No bone is deleted/merged/renamed; unmapped target bones stay at rest.
  * Geometry, shape keys, materials and physics are never touched.

Method (canonical three-rig pipeline, §2, pilot simplification):
  UAL Godot build rig (Rigify DEF- names, 53 joints) is the SOURCE rig.
  The Superhero Female .glb rig (UE-style names, 65 joints) is BOTH the
  canonical rig and the target (Pilot 1: mapping B is identity, so the only
  mapping exercised is table A, source -> canonical, below).
  Transfer is world-space delta retargeting: for each mapped bone,
      W_tgt(t) = W_tgt_rest . (W_src_rest^-1 . W_src(t))
  i.e. the source bone's world-space motion delta from its rest pose is
  applied on top of the target bone's rest pose. Pelvis/root translation
  deltas are scaled by the leg-length ratio (target / source), per §2
  proportion compensation. Rotations are transferred as rotations.

Run:
  blender -b --factory-startup -noaudio --python retarget_pilot.py -- \
      --base  /path/quaternius-standard-female.glb \
      --ual   /path/AnimationLibrary_Godot_Standard.gltf \
      --clip  Walk_Loop \
      --out   /path/pilot_female_walkloop.glb \
      --workdir /path/pilot/
"""
import bpy, json, math, os, sys
from mathutils import Matrix, Vector

# ---------------------------------------------------------------- args
argv = sys.argv[sys.argv.index("--") + 1:]
def arg(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default
BASE   = arg("--base")
UAL    = arg("--ual")
CLIP   = arg("--clip", "Walk_Loop")
OUT    = arg("--out")
WORK   = arg("--workdir", ".")
os.makedirs(WORK, exist_ok=True)

# ---------------------------------------------------------------- mapping A
# source (UAL Rigify DEF-) -> canonical/target (Quaternius UE-style)
MAP = {
    "root": "root",
    "DEF-hips": "pelvis",
    "DEF-spine.001": "spine_01",
    "DEF-spine.002": "spine_02",
    "DEF-spine.003": "spine_03",
    "DEF-neck": "neck_01",
    "DEF-head": "Head",
}
for side_src, side_tgt in (("L", "l"), ("R", "r")):
    MAP[f"DEF-shoulder.{side_src}"]  = f"clavicle_{side_tgt}"
    MAP[f"DEF-upper_arm.{side_src}"] = f"upperarm_{side_tgt}"
    MAP[f"DEF-forearm.{side_src}"]   = f"lowerarm_{side_tgt}"
    MAP[f"DEF-hand.{side_src}"]      = f"hand_{side_tgt}"
    for fin_src, fin_tgt in (("f_index", "index"), ("f_middle", "middle"),
                             ("f_pinky", "pinky"), ("f_ring", "ring"),
                             ("thumb", "thumb")):
        for seg in ("01", "02", "03"):
            MAP[f"DEF-{fin_src}.{seg}.{side_src}"] = f"{fin_tgt}_{seg}_{side_tgt}"
    MAP[f"DEF-thigh.{side_src}"] = f"thigh_{side_tgt}"
    MAP[f"DEF-shin.{side_src}"]  = f"calf_{side_tgt}"
    MAP[f"DEF-foot.{side_src}"]  = f"foot_{side_tgt}"
    MAP[f"DEF-toe.{side_src}"]   = f"ball_{side_tgt}"
# Target bones with NO source counterpart (stay at rest, preserved):
# index/middle/pinky/ring/thumb _04_leaf_*, ball_leaf_*  (12 leaf bones)

TRANSLATION_BONES = {"root", "pelvis"}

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

def preservation_snapshot(arm, meshes):
    """Everything §5 of the spec says must not change."""
    bones = []
    for b in arm.data.bones:
        bones.append({"name": b.name,
                      "parent": b.parent.name if b.parent else None})
    mesh_info = []
    total_shape_keys = 0
    for m in meshes:
        sk = []
        if m.data.shape_keys:
            sk = [kb.name for kb in m.data.shape_keys.key_blocks]
        total_shape_keys += max(0, len(sk) - 1)  # minus Basis
        mesh_info.append({
            "name": m.name,
            "vertices": len(m.data.vertices),
            "polygons": len(m.data.polygons),
            "shape_keys": sk,
            "materials": [ms.material.name if ms.material else None
                          for ms in m.material_slots],
        })
    return {"armature": arm.name,
            "bone_count": len(bones),
            "bones": bones,
            "meshes": mesh_info,
            "mesh_count": len(mesh_info),
            "total_shape_keys_excl_basis": total_shape_keys}

def render_rest(arm, meshes, tag):
    """Front + three-quarter rest-pose renders, fixed rig, for before/after compare."""
    prev = arm.data.pose_position
    arm.data.pose_position = 'REST'
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_WORKBENCH'
    scene.display.shading.light = 'STUDIO'
    scene.display.shading.color_type = 'TEXTURE'
    # Fixed viewport background so before/after renders are pixel-comparable
    # (a mismatched world background once faked a 95% pixel diff).
    scene.display.shading.background_type = 'VIEWPORT'
    scene.display.shading.background_color = (0.05, 0.05, 0.05)
    scene.render.resolution_x = 256
    scene.render.resolution_y = 256
    scene.render.film_transparent = False
    # Explicit fixed world background in BOTH render scripts: Workbench
    # F12 renders take the background from the world, and the two scripts
    # otherwise end up with different default worlds (dark vs light),
    # which fakes a huge before/after pixel diff.
    w = bpy.data.worlds.new("PilotBG")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.23, 0.23, 0.23, 1.0)
    scene.world = w
    cam_data = bpy.data.cameras.new("Cam")
    cam = bpy.data.objects.new("Cam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    target = Vector((0, 0, 0.9))
    for name, loc in (("front", (0.0, -4.2, 1.0)), ("threequarter", (3.0, -3.0, 1.3))):
        cam.location = loc
        direction = target - Vector(loc)
        cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
        scene.render.filepath = os.path.join(WORK, f"rest_{tag}_{name}.png")
        bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam, do_unlink=True)
    # CRITICAL: restore POSE mode. Leaving pose_position='REST' makes the
    # glTF exporter sample the rest pose for every animation key (it reads
    # evaluated bone matrices, which REST mode pins to rest) — the baked
    # clip then exports as a constant pose. Found in pilot debugging.
    arm.data.pose_position = prev

# ---------------------------------------------------------------- 1. target first (baseline + renders)
clean_scene()
tgt_objs = import_gltf(BASE)
TGT = find_armature(tgt_objs)
tgt_meshes = [o for o in tgt_objs if o.type == 'MESH']
baseline = preservation_snapshot(TGT, tgt_meshes)
with open(os.path.join(WORK, "baseline_blender.json"), "w") as f:
    json.dump(baseline, f, indent=1)
render_rest(TGT, tgt_meshes, "before")

# leg-length ratio for root/pelvis translation compensation
def bone_len(arm, name):
    return arm.data.bones[name].length
tgt_leg = bone_len(TGT, "thigh_l") + bone_len(TGT, "calf_l")

# ---------------------------------------------------------------- 2. source + clip
src_objs = import_gltf(UAL)
SRC = find_armature(src_objs)
src_leg = bone_len(SRC, "DEF-thigh.L") + bone_len(SRC, "DEF-shin.L")
trans_scale = tgt_leg / src_leg if src_leg else 1.0

action = bpy.data.actions.get(CLIP) or bpy.data.actions.get(CLIP + "_Rig")
if action is None:
    cands = [a for a in bpy.data.actions if a.name.startswith(CLIP)]
    action = cands[0] if cands else None
if action is None:
    raise SystemExit(f"clip action {CLIP!r} not found; have {[a.name for a in bpy.data.actions]}")
SRC.animation_data_create()
SRC.animation_data.action = action
f_start, f_end = int(action.frame_range[0]), int(action.frame_range[1])
scene = bpy.context.scene
scene.frame_start, scene.frame_end = f_start, f_end

# rest world matrices (frame = clip start is NOT rest; use pose at action's
# rest: evaluate source with no action for true rest)
SRC.animation_data.action = None
bpy.context.view_layer.update()
src_rest = {s: (SRC.matrix_world @ SRC.pose.bones[s].matrix).copy()
            for s in MAP if s in SRC.pose.bones}
tgt_rest = {t: (TGT.matrix_world @ TGT.pose.bones[t].matrix).copy()
            for t in MAP.values() if t in TGT.pose.bones}
missing = [(s, t) for s, t in MAP.items()
           if s not in SRC.pose.bones or t not in TGT.pose.bones]
if missing:
    raise SystemExit(f"mapping pairs missing on a rig: {missing}")
SRC.animation_data.action = action

# ---------------------------------------------------------------- 3. bake the retarget
# Phase 1: sample the SOURCE per frame and compute desired target pose
# matrices (armature space) with pure matrix math. Phase 2 then writes
# matrix_basis + keys with NO depsgraph updates in between — evaluating
# the target while its own action is being authored would overwrite the
# hand-set pose with the action's interpolated values (found in pilot
# debugging: only frames 0 and N survived). Do not "simplify" this back.
for pb in TGT.pose.bones:
    pb.rotation_mode = 'QUATERNION'

# hierarchy order: parents before children
ordered = sorted(MAP.items(), key=lambda kv: len(
    [a for a in TGT.data.bones[kv[1]].parent_recursive]) if kv[1] in TGT.data.bones else 0)

tgt_world_inv = TGT.matrix_world.inverted()
frames_data = []  # per frame: {target bone: matrix_basis}
for frame in range(f_start, f_end + 1):
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    arm_pose = {}   # target bone -> desired pose matrix (armature space)
    basis = {}
    for s_name, t_name in ordered:
        spb = SRC.pose.bones[s_name]
        w_src = SRC.matrix_world @ spb.matrix
        delta = src_rest[s_name].inverted() @ w_src
        desired_world = tgt_rest[t_name] @ delta
        if t_name in TRANSLATION_BONES:
            rest_t = tgt_rest[t_name].translation
            src_delta_t = w_src.translation - src_rest[s_name].translation
            desired_world.translation = rest_t + src_delta_t * trans_scale
        arm_pose[t_name] = tgt_world_inv @ desired_world
        bone = TGT.data.bones[t_name]
        if bone.parent and bone.parent.name in arm_pose:
            parent_rel = bone.parent.matrix_local.inverted() @ bone.matrix_local
            basis[t_name] = (arm_pose[bone.parent.name] @ parent_rel).inverted() @ arm_pose[t_name]
        elif bone.parent:
            # parent not mapped: parent stays at rest, its pose matrix is
            # its rest (matrix_local) — use that.
            parent_rel = bone.parent.matrix_local.inverted() @ bone.matrix_local
            basis[t_name] = (bone.parent.matrix_local @ parent_rel).inverted() @ arm_pose[t_name]
        else:
            basis[t_name] = bone.matrix_local.inverted() @ arm_pose[t_name]
    frames_data.append(basis)

# Phase 2: write keys. No view_layer.update() anywhere in this phase.
new_action = bpy.data.actions.new(f"UAL_{CLIP}_on_QuaterniusFemale")
TGT.animation_data_create()
TGT.animation_data.action = new_action
for i, basis in enumerate(frames_data):
    frame = f_start + i
    for t_name, mat in basis.items():
        tpb = TGT.pose.bones[t_name]
        tpb.matrix_basis = mat
        tpb.keyframe_insert("rotation_quaternion", frame=frame)
        tpb.keyframe_insert("location", frame=frame)

bake_info = {"clip": CLIP, "frames": [f_start, f_end],
             "mapped_bones": len(MAP), "translation_scale_leg_ratio": trans_scale,
             "action": new_action.name}
with open(os.path.join(WORK, "bake_info.json"), "w") as f:
    json.dump(bake_info, f, indent=1)

# ---------------------------------------------------------------- 4. export target only (official glTF exporter)
for o in src_objs:
    bpy.data.objects.remove(o, do_unlink=True)
# The glTF exporter's ACTIONS mode exports every Action in the file —
# purge the source rig's actions so ONLY the baked pilot action ships.
for a in list(bpy.data.actions):
    if a != new_action:
        bpy.data.actions.remove(a)
bpy.ops.object.select_all(action='DESELECT')
TGT.select_set(True)
for m in tgt_meshes:
    m.select_set(True)
bpy.context.view_layer.objects.active = TGT
scene.frame_set(f_start)
TGT.data.pose_position = 'POSE'
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB',
                          use_selection=True, export_animations=True,
                          export_animation_mode='ACTIONS',
                          export_optimize_animation_size=False,
                          export_apply=False)
# NOTE: default optimize_animation_size collapsed the baked clip to
# 2 keys per channel in testing (33 keys in the Action, 2 in the file);
# optimize OFF exports all keys. And pose_position must be 'POSE' at
# export time (see render_rest) or every key samples the rest pose.
# Also note: a plain import->export round-trip of the untouched base
# re-splits 4 body vertices at a seam (7376 -> 7380) — a Blender glTF
# round-trip artifact, NOT a retarget change (control-tested).
print("PILOT EXPORT DONE:", OUT)
