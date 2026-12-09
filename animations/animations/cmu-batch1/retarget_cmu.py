#!/usr/bin/env python3
# retarget_cmu.py — CMU MoCap (cgspeed BVH mirror) -> Quaternius canonical base
#
# Batch-1 pipeline for mhvnsnt/XXXSL, animations/cmu-batch1/.
# See CMU_BATCH1_REPORT.md sections 2 and 4 for the method this script
# implements; see selection.json for the 114-clip batch-1 curation.
#
# METHOD (industry-standard, preservation-first — NO hand-built retargeter):
#   * Motion comes from Blender 4.2.9's OFFICIAL BVH importer
#     (bpy.ops.import_anim.bvh) and leaves through Blender's OFFICIAL
#     glTF exporter (bpy.ops.export_scene.gltf). This script only drives
#     those two tools and the documented rotation-delta transfer between
#     them. It never re-implements BVH parsing, skinning, or glTF writing.
#   * Transfer is world-space rotation-delta retargeting:
#         q_desired = (q_src * q_src_rest^-1) * q_tgt_rest
#     with desired world matrices rebuilt by walking the TARGET's own
#     hierarchy, so bone lengths are the target's by construction and
#     nothing stretches.
#   * Rest poses are sampled from edit-bone matrix_local (deterministic
#     for both rigs; reading pose-bone matrices after clearing the BVH
#     action does NOT relax the pose in background mode — report bug #1).
#   * The full world-delta form W_tgt_rest * (W_src_rest^-1 * W_src) is
#     NOT used: CMU subjects travel metres and the per-bone translation
#     scatter blows joints out to 24-67 m (report bug #2). Rotations
#     transfer; translations come from the target rest pose, except the
#     pelvis (see below).
#   * Pelvis translation: X/Y relative to the clip's first kept frame,
#     Z relative to the clip's standing hips height (85th percentile of
#     source hips Z), all scaled by the leg-length ratio (target / source,
#     ~0.059 for CMU subjects). The BVH root rest sits at the origin, so
#     rest-relative Z would otherwise double-count standing height and
#     export the pelvis at ~1.92 m (report bug #3).
#   * Calibration frame: every cgspeed BVH prepends one T-pose
#     calibration frame; frame 0 is dropped before sampling, plus a
#     rest-energy trim of dead leading/trailing frames (report bug #4).
#   * Resample: 120 fps BVH -> 30 fps output (stride 4, endpoint key
#     kept), capped at 480 keys/clip.
#   * Export traps (all honoured): ACTIONS mode with every non-baked
#     action purged, export_optimize_animation_size=False,
#     pose_position='POSE' at export, two-phase bake with NO depsgraph
#     updates while keys are written.
#
# INPUTS (the BVHs are the missing input — they are NOT in the repo):
#   * Base: a COPY of the Quaternius Superhero Female GLB (canonical
#     base). The script only reads it; run_batch.sh hashes it before and
#     after the batch and aborts if it changed.
#   * BVH: data/<subject:03d>/<SS>_<TT>.bvh from the cgspeed mirror
#     github.com/una-dinosauria/cmu-mocap (branch master) — 113 files,
#     86 MB. run_batch.sh downloads each clip from the mirror and checks
#     the BVH HIERARCHY header before calling this script. If the mirror
#     is unreachable, re-run once it is back:
#         ./run_batch.sh --base <base.glb> --out animations/cmu-batch1
#     The official upstream zip (mocap.cs.cmu.edu/allasfamc.zip,
#     CMU_allasfamc.zip, 1,083,549,385 bytes) is a separate source and is
#     NOT used by this pipeline.
#
# USAGE (Blender 4.2.9, background mode — this VM has no Blender; run it
# where Blender 4.2.9 is installed, e.g. a workstation or a free GPU box):
#   blender --background --python retarget_cmu.py -- \
#       --base <QuaterniusFemale.glb> --bvh <02_01.bvh> \
#       --id 02_01 --category walk --out cmu_02_01_walk.glb \
#       --workdir work
#
# OUTPUTS: <out> GLB + work/<SS_TT>.json bake record. Verify with
# verify_glb.py; the batch-1 expected key counts live in selection.json.
#
# LICENCE: CMU MoCap data is free for all uses (may be copied, modified
# and redistributed, including in commercial products; the data itself
# may not be resold as motion data). Credit: "The data used in this
# project was obtained from mocap.cs.cmu.edu. The database was created
# with funding from NSF EIA-0196217." BVH conversion by Bruce Hahne
# (cgspeed), no additional restrictions (see READMEFIRST.txt).

import argparse
import hashlib
import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Quaternion, Vector

# ---------------------------------------------------------------- mapping
# CMU/cgspeed 31-bone skeleton -> canonical 65-joint rig, 26 mapped pairs
# (report section 2). Source names verified against the mirror BVH
# hierarchy (02_01.bvh: 31 joints); target names verified against the
# exported batch-1 GLBs (65 skin joints, identical name list in all 114).
# Zero-offset structural joints intentionally UNMAPPED: LHipJoint,
# RHipJoint, Neck1, LeftFingerBase, RightFingerBase. Target bones with no
# CMU counterpart (root, finger segments 02/03, middle/ring/pinky chains,
# leaf bones, ball_leaf) stay at rest.
MAPPING = {
    "Hips":         "pelvis",
    "LowerBack":    "spine_01",
    "Spine":        "spine_02",
    "Spine1":       "spine_03",
    "Neck":         "neck_01",
    "Head":         "Head",
    "LeftShoulder": "clavicle_l",
    "RightShoulder": "clavicle_r",
    "LeftArm":      "upperarm_l",
    "RightArm":     "upperarm_r",
    "LeftForeArm":  "lowerarm_l",
    "RightForeArm": "lowerarm_r",
    "LeftHand":     "hand_l",
    "RightHand":    "hand_r",
    "LeftHandIndex1":  "index_01_l",
    "RightHandIndex1": "index_01_r",
    "LThumb":       "thumb_01_l",
    "RThumb":       "thumb_01_r",
    "LeftUpLeg":    "thigh_l",
    "RightUpLeg":   "thigh_r",
    "LeftLeg":      "calf_l",
    "RightLeg":     "calf_r",
    "LeftFoot":     "foot_l",
    "RightFoot":    "foot_r",
    "LeftToeBase":  "ball_l",
    "RightToeBase": "ball_r",
}
SOURCE_LEG = ("LeftUpLeg", "LeftLeg")     # thigh + calf, source side
TARGET_LEG = ("thigh_l", "calf_l")        # thigh + calf, target side
SRC_FPS = 120.0
OUT_FPS = 30.0
STRIDE = 4                                # 120 fps -> 30 fps
MAX_KEYS = 480
LEG_SCALE_LO, LEG_SCALE_HI = 0.04, 0.08   # sanity band around ~0.059
TRIM_FRACTION = 0.01                      # rest-energy trim threshold


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rest_maps(arm_obj):
    """{bone_name: (rest_matrix, rest_quaternion, rest_translation)}.

    All in ARMATURE space, from edit-bone matrix_local (deterministic
    for both rigs; report bug #1 fix). Both armatures are imported at
    the origin with identity object transforms (asserted in main), so
    armature space is the shared space the rotation-delta transfer
    assumes.
    """
    bpy.context.view_layer.objects.active = arm_obj
    bpy.ops.object.mode_set(mode="EDIT")
    try:
        out = {}
        for eb in arm_obj.data.edit_bones:
            w = eb.matrix.copy()
            out[eb.name] = (w, w.to_quaternion(), w.translation.copy())
        return out
    finally:
        bpy.ops.object.mode_set(mode="OBJECT")


def bone_length_edit(arm_obj, bone_name):
    """Rest length of an edit bone (head->tail distance)."""
    bpy.context.view_layer.objects.active = arm_obj
    bpy.ops.object.mode_set(mode="EDIT")
    try:
        eb = arm_obj.data.edit_bones[bone_name]
        return (eb.tail - eb.head).length
    finally:
        bpy.ops.object.mode_set(mode="OBJECT")


def find_armature(exclude=()):
    for ob in bpy.context.scene.objects:
        if ob.type == "ARMATURE" and ob.name not in exclude:
            return ob
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--bvh", required=True)
    ap.add_argument("--id", required=True, help="SS_TT, e.g. 02_01")
    ap.add_argument("--category", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workdir", default="work")
    args = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])

    ss_tt = args.id
    action_name = "CMU_%s_on_QuaterniusFemale" % ss_tt
    base_sha_before = sha256_file(args.base)

    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.fps = int(OUT_FPS)

    # --- import the base (COPY semantics: read-only, never written back)
    bpy.ops.import_scene.gltf(filepath=args.base)
    tgt = find_armature()
    assert tgt is not None, "no armature in base GLB"
    tgt_bones = [b.name for b in tgt.data.bones]
    assert len(tgt_bones) == 65, "expected 65-joint canonical rig, got %d" % len(tgt_bones)
    for src, dst in MAPPING.items():
        assert dst in tgt_bones, "target bone missing: %s" % dst

    # --- import the motion with the OFFICIAL BVH importer
    # update_scene_fps=False: the importer must NOT reset the scene to
    # the BVH's 120 fps — output keys are baked at 30 fps.
    before = {ob.name for ob in scene.objects}
    bpy.ops.import_anim.bvh(filepath=args.bvh, update_scene_fps=False)
    scene.render.fps = int(OUT_FPS)
    new_objs = [ob for ob in scene.objects if ob.name not in before]
    src = next((ob for ob in new_objs if ob.type == "ARMATURE"), None)
    assert src is not None, "BVH import produced no armature"
    src_bones = [b.name for b in src.data.bones]
    assert len(src_bones) == 31, "expected 31-bone CMU skeleton, got %d" % len(src_bones)
    for s in MAPPING:
        assert s in src_bones, "source bone missing: %s" % s
    assert src.animation_data and src.animation_data.action, "BVH import produced no action"
    src_action = src.animation_data.action
    act_start, act_end = (int(round(v)) for v in src_action.frame_range)
    n_frames = act_end - act_start + 1
    assert n_frames >= 8, "BVH too short: %d frames" % n_frames

    # --- rest poses (edit-bone matrix_local, both rigs) + the shared-
    # space assertion: both armatures must sit at the origin with
    # identity rotation, or the rotation-delta transfer's shared-space
    # assumption does not hold.
    for arm in (src, tgt):
        loc_ok = arm.matrix_world.translation.length < 1e-6
        rot_ok = arm.matrix_world.to_quaternion().angle < 1e-6
        assert loc_ok and rot_ok, "armature %s is not at identity transform" % arm.name
    src_rest = rest_maps(src)
    tgt_rest = rest_maps(tgt)

    # --- leg-length ratio (target / source, ~0.059 for CMU subjects)
    src_leg = sum(bone_length_edit(src, b) for b in SOURCE_LEG)
    tgt_leg = sum(bone_length_edit(tgt, b) for b in TARGET_LEG)
    leg_scale = tgt_leg / src_leg
    assert LEG_SCALE_LO < leg_scale < LEG_SCALE_HI, \
        "leg scale %.4f outside sanity band" % leg_scale

    # --- target hierarchy walk order + rest-local matrices
    tgt_parent = {b.name: (b.parent.name if b.parent else None)
                  for b in tgt.data.bones}
    order = []
    def walk(name):
        order.append(name)
        for b in tgt.data.bones:
            if b.parent and b.parent.name == name:
                walk(b.name)
    walk(next(b.name for b in tgt.data.bones if b.parent is None))
    assert len(order) == 65
    tgt_local_rest = {}
    for name in order:
        w = tgt_rest[name][0]
        p = tgt_parent[name]
        tgt_local_rest[name] = (tgt_rest[p][0].inverted() @ w) if p else w.copy()

    # --- PHASE 1 (compute): evaluate the source pose at every kept frame.
    # Frame 0 of the action is the cgspeed T-pose calibration frame: drop
    # it. One depsgraph evaluation per kept frame; read hips position and
    # mapped-bone world quaternions. No keys are written in this phase.
    kept = list(range(act_start + 1, act_end + 1))  # calibration dropped
    hips_z, hips_xy, src_quat = [], [], {}
    for f in kept:
        scene.frame_set(f)
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        src_eval = src.evaluated_get(dg)
        # pose_bone.matrix is in ARMATURE space; hips translation likewise.
        pb = src_eval.pose.bones["Hips"]
        hips_z.append(pb.matrix.translation.z)
        hips_xy.append((pb.matrix.translation.x, pb.matrix.translation.y))
        for s in MAPPING:
            src_quat.setdefault(s, []).append(
                src_eval.pose.bones[s].matrix.to_quaternion())

    # Standing hips height: 85th percentile of source hips Z (report bug
    # #3 fix — the BVH root rest sits at the origin, so rest-relative Z
    # would double-count standing height).
    zs = sorted(hips_z)
    stand_z = zs[min(len(zs) - 1, int(0.85 * len(zs)))]
    anchor_x, anchor_y = hips_xy[0]

    # Rest-energy trim: drop dead leading/trailing kept frames whose
    # motion energy is < 1% of the clip peak (rotation deltas of the
    # mapped bones + hips travel, leg-normalised).
    energy = [0.0]
    for i in range(1, len(kept)):
        e = 0.0
        for s in MAPPING:
            e += (src_quat[s][i] @ src_quat[s][i - 1].inverted()).angle
        e += ((hips_xy[i][0] - hips_xy[i - 1][0]) ** 2 +
              (hips_xy[i][1] - hips_xy[i - 1][1]) ** 2 +
              (hips_z[i] - hips_z[i - 1]) ** 2) ** 0.5 / src_leg
        energy.append(e)
    if len(energy) > 1:
        energy[0] = energy[1]  # frame 0 has no predecessor; never trim it by default
    peak = max(energy) or 1.0
    trim_start = 0
    while trim_start < len(kept) - 1 and energy[trim_start] < TRIM_FRACTION * peak:
        trim_start += 1
    trim_end = 0
    while trim_end < len(kept) - 1 - trim_start and \
            energy[len(kept) - 1 - trim_end] < TRIM_FRACTION * peak:
        trim_end += 1
    kept_t = kept[trim_start:len(kept) - trim_end] if trim_end else kept[trim_start:]
    hips_z_t = hips_z[trim_start:len(hips_z) - trim_end] if trim_end else hips_z[trim_start:]
    hips_xy_t = hips_xy[trim_start:len(hips_xy) - trim_end] if trim_end else hips_xy[trim_start:]
    src_quat_t = {s: (v[trim_start:len(v) - trim_end] if trim_end else v[trim_start:])
                  for s, v in src_quat.items()}
    # Re-anchor after the trim (first KEPT frame, post-trim).
    anchor_x, anchor_y = hips_xy_t[0]
    zs_t = sorted(hips_z_t)
    stand_z = zs_t[min(len(zs_t) - 1, int(0.85 * len(zs_t)))]

    # Resample 120 -> 30 fps (stride 4), endpoint key kept, cap 480.
    stride = STRIDE
    while True:
        sampled = list(range(0, len(kept_t), stride))
        if sampled[-1] != len(kept_t) - 1:
            sampled.append(len(kept_t) - 1)
        if len(sampled) <= MAX_KEYS or stride >= 64:
            break
        stride *= 2

    # Desired target world rotations + pelvis translation, per sampled frame.
    # Rotation-delta transfer, target hierarchy rebuild (report section 2).
    frames_out = []
    for idx in sampled:
        # source world rotation per mapped bone at this frame
        r_des_world = {}
        for s, t in MAPPING.items():
            q_src = src_quat_t[s][idx]
            q_src_rest = src_rest[s][1]
            q_tgt_rest = tgt_rest[t][1]
            r_des_world[t] = (q_src @ q_src_rest.inverted()) @ q_tgt_rest
        # pelvis translation: X/Y vs first kept frame, Z vs standing
        # height, scaled by the leg-length ratio.
        dx = (hips_xy_t[idx][0] - anchor_x) * leg_scale
        dy = (hips_xy_t[idx][1] - anchor_y) * leg_scale
        dz = (hips_z_t[idx] - stand_z) * leg_scale
        pelvis_delta = Vector((dx, dy, dz))
        # Walk the target hierarchy top-down, building desired world
        # matrices from the target's own rest offsets.
        w_des = {}
        for name in order:
            p = tgt_parent[name]
            rest_loc = tgt_local_rest[name]
            if name in r_des_world:
                r_world = r_des_world[name]
            else:
                r_world = tgt_rest[name][1]  # unmapped: stays at rest
            if p is None:
                w_des[name] = Matrix.Translation(tgt_rest[name][2]) @ r_world.to_matrix().to_4x4()
            else:
                parent_w = w_des[p]
                trans = parent_w @ Vector(rest_loc.translation)
                if name == "pelvis":
                    trans = trans + pelvis_delta
                w_des[name] = Matrix.Translation(trans) @ r_world.to_matrix().to_4x4()
        # Pose-bone matrix_basis per bone, relative to rest.
        basis = {}
        for name in order:
            p = tgt_parent[name]
            parent_term = (w_des[p] @ tgt_local_rest[name]) if p else tgt_local_rest[name]
            basis[name] = parent_term.inverted() @ w_des[name]
        frames_out.append(basis)

    # --- PHASE 2 (bake): write keys. NO depsgraph updates in this loop.
    for pb in tgt.pose.bones:
        pb.rotation_mode = "QUATERNION"
    action = bpy.data.actions.new(name=action_name)
    if tgt.animation_data is None:
        tgt.animation_data_create()
    tgt.animation_data.action = action
    scene.frame_start, scene.frame_end = 0, len(frames_out) - 1
    pelvis_pb = tgt.pose.bones["pelvis"]
    for i, basis in enumerate(frames_out):
        for name in order:
            pb = tgt.pose.bones[name]
            pb.matrix_basis = basis[name]
        # key the bones that move: mapped rotations + pelvis location.
        # Unmapped bones keep rest pose (no keys); the exporter still
        # writes their constant TRS channels (195 channels total).
        for s, t in MAPPING.items():
            tgt.pose.bones[t].keyframe_insert(data_path="rotation_quaternion", frame=i)
        pelvis_pb.keyframe_insert(data_path="location", frame=i)
    # (action.frame_range is read-only — it derives from the keys.)

    # Purge every non-baked action (incl. the BVH source action), then
    # remove the source armature so the export sees one armature only.
    for act in list(bpy.data.actions):
        if act is not action:
            bpy.data.actions.remove(act)
    bpy.data.objects.remove(src, do_unlink=True)

    # --- export with the OFFICIAL glTF exporter (report export traps)
    tgt.data.pose_position = "POSE"
    bpy.ops.export_scene.gltf(
        filepath=args.out,
        export_format="GLB",
        export_animations=True,
        export_animation_mode="ACTIONS",
        export_optimize_animation_size=False,
        export_nla_strips=False,
        export_force_sampling=False,
    )

    # --- bake record
    record = {
        "cmu": ss_tt,
        "category": args.category,
        "animation": action_name,
        "bvh": os.path.basename(args.bvh),
        "bvh_sha256": sha256_file(args.bvh),
        "bvh_frames": n_frames,
        "calibration_frame_dropped": 1,
        "trim_start_frames": trim_start,
        "trim_end_frames": trim_end,
        "stride": stride,
        "keys": len(frames_out),
        "duration_s": round((len(frames_out) - 1) / OUT_FPS, 3),
        "leg_scale": round(leg_scale, 6),
        "standing_hips_z_src": round(stand_z, 4),
        "base_sha256_before": base_sha_before,
        "base_sha256_after_import": sha256_file(args.base),
        "base_unchanged": base_sha_before == sha256_file(args.base),
        "joints": len(tgt_bones),
        "mapped_pairs": len(MAPPING),
    }
    os.makedirs(args.workdir, exist_ok=True)
    with open(os.path.join(args.workdir, "%s.json" % ss_tt), "w") as f:
        json.dump(record, f, indent=2)
    print("RETARGET OK %s keys=%d duration=%.3fs leg_scale=%.4f" % (
        ss_tt, len(frames_out), record["duration_s"], leg_scale))


if __name__ == "__main__":
    main()
