#!/usr/bin/env python3
"""
XXXSL per-girl bake — UAL1 clips onto an in-game girl's own rig.

Generalisation of the proven Lucia bake
(xxxsl-game/defect-study/battle-fix/bake_lucia_anims.py): world-space
ROTATION-delta transfer composed down the target hierarchy,
    q_des(t) = (q_src(t) . q_src_rest^-1) . q_tgt_rest
rests from edit-bone matrix_local, two-phase bake (sample all frames,
then write analytic basis keys), evaluated-pose verification per clip
before export, NLA_TRACKS export. Hip translation: vertical only,
scaled by leg-length ratio (clips are in-place; the game root moves
the girl) — same as the Lucia bake.

Differences from the Lucia run: the target is a plain in-game GLB
(no authored .blend, no D0 object deletion, no constraint drivers —
the constraint strip is kept as a harmless no-op), and the mapping
table B is per-girl (--girl). Originals are READ-ONLY; the output is
a NEW file. Preservation snapshot (bones/parents, mesh verts, shape
key names) is written before the bake; the caller byte-compares the
output GLB against it.

Run:
  blender -b --factory-startup -noaudio --python bake_girl_anims.py -- \
      --target <girl.glb> --ual <UAL1_Standard.glb> --girl frieren \
      --out <out.glb> --workdir <dir>
"""
import bpy, json, math, os, sys
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index("--") + 1:]
def arg(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default
TARGET = arg("--target")
UAL = arg("--ual")
GIRL = arg("--girl")
OUT = arg("--out")
WORK = arg("--workdir", ".")
os.makedirs(WORK, exist_ok=True)
LOG = []
def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s)
    print("BAKE:", s, flush=True)

# ------------------------------------------------------------ mappings
# source (UAL Rigify DEF-) -> [target bones]. Extra target segments
# share the neighbouring source delta (Lucia-bake rule).
MAPS = {}
m = {
    "DEF-hips": ["DEF-spine"],
    "DEF-spine.001": ["DEF-spine.001"],
    "DEF-spine.002": ["DEF-spine.002"],
    "DEF-spine.003": ["DEF-spine.003", "DEF-spine.004",
                      "DEF-spine.005", "DEF-spine.006"],
    "DEF-neck": ["neck"],
    "DEF-head": ["head"],
}
for s in ("L", "R"):
    m[f"DEF-shoulder.{s}"] = [f"DEF-shoulder.{s}"]
    m[f"DEF-upper_arm.{s}"] = [f"DEF-upper_arm.{s}", f"DEF-upper_arm.{s}.001"]
    m[f"DEF-forearm.{s}"] = [f"DEF-forearm.{s}", f"DEF-forearm.{s}.001"]
    m[f"DEF-hand.{s}"] = [f"DEF-hand.{s}"]
    for f in ("f_index", "f_middle", "f_ring", "f_pinky", "thumb"):
        for seg in ("01", "02", "03"):
            m[f"DEF-{f}.{seg}.{s}"] = [f"DEF-{f}.{seg}.{s}"]
    m[f"DEF-thigh.{s}"] = [f"DEF-thigh.{s}", f"DEF-thigh.{s}.001"]
    m[f"DEF-shin.{s}"] = [f"DEF-shin.{s}", f"DEF-shin.{s}.001"]
    m[f"DEF-foot.{s}"] = [f"DEF-foot.{s}"]
    m[f"DEF-toe.{s}"] = [f"DEF-toe.{s}"]
MAPS["frieren"] = (m, "DEF-spine", "DEF-thigh.L", "DEF-shin.L")

m = {
    "DEF-hips": ["hip"],
    "DEF-spine.001": ["abdomenLower"],
    "DEF-spine.002": ["abdomenUpper"],
    "DEF-spine.003": ["chestLower", "chestUpper"],
    "DEF-neck": ["neckLower", "neckUpper"],
    "DEF-head": ["head"],
}
for s, p in (("L", "l"), ("R", "r")):
    tw = "left" if s == "L" else "right"
    m[f"DEF-shoulder.{s}"] = [f"{p}Collar"]
    m[f"DEF-upper_arm.{s}"] = [f"{p}ShldrBend", f"{p}ShldrTwist"]
    m[f"DEF-forearm.{s}"] = [f"{p}ForearmBend", f"{p}ForearmTwist"]
    m[f"DEF-hand.{s}"] = [f"{p}Hand"]
    for f, pf in (("f_index", "Index"), ("f_middle", "Mid"),
                  ("f_ring", "Ring"), ("f_pinky", "Pinky"),
                  ("thumb", "Thumb")):
        for seg in ("1", "2", "3"):
            m[f"DEF-{f}.0{seg}.{s}"] = [f"{p}{pf}{seg}"]
    m[f"DEF-thigh.{s}"] = [f"{p}ThighBend", f"{tw}ThighTwist"]
    m[f"DEF-shin.{s}"] = [f"{tw}Shin"]
    m[f"DEF-foot.{s}"] = [f"{p}Foot", f"{p}Metatarsals"]
    m[f"DEF-toe.{s}"] = [f"{p}Toe"]
MAPS["katarin"] = (m, "hip", "lThighBend", "leftShin")

MAP, TRANSLATION_TARGET, LEG_A, LEG_B = MAPS[GIRL]
TRANSLATION_SOURCE = "DEF-hips"
SRC_OF = {}
for src, tgts in MAP.items():
    for t in tgts:
        SRC_OF[t] = src

SKIP_CLIPS = {"A_TPose"}

# ------------------------------------------------------------ scene
bpy.ops.wm.read_factory_settings(use_empty=True)

def import_gltf(path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    return [o for o in bpy.data.objects if o not in before]

tgt_objs = import_gltf(TARGET)
TGT = next(o for o in tgt_objs if o.type == 'ARMATURE')
tgt_meshes = [o for o in tgt_objs if o.type == 'MESH']
log("target:", TGT.name, len(TGT.data.bones), "bones,",
    len(tgt_meshes), "meshes")

def snapshot(arm, meshes):
    return {
        "bones": [{"name": b.name, "parent": b.parent.name if b.parent else None}
                  for b in arm.data.bones],
        "meshes": [{"name": mm.name, "verts": len(mm.data.vertices),
                    "polys": len(mm.data.polygons),
                    "shape_keys": ([kb.name for kb in mm.data.shape_keys.key_blocks]
                                   if mm.data.shape_keys else [])}
                   for mm in meshes],
    }

baseline = snapshot(TGT, tgt_meshes)
with open(os.path.join(WORK, "baseline_blender.json"), "w") as f:
    json.dump(baseline, f, indent=1)
log("baseline:", len(baseline["bones"]), "bones,",
    sum(len(x["shape_keys"]) - 1 for x in baseline["meshes"] if x["shape_keys"]),
    "shape keys (excl basis)")

# strip constraints (no-op on a GLB import; kept for parity/safety)
removed = 0
for ob in tgt_objs:
    if ob.type == 'ARMATURE':
        for pb in ob.pose.bones:
            for c in list(pb.constraints):
                pb.constraints.remove(c)
                removed += 1
log("constraints removed:", removed)
# disconnect connected bones so pose locations are honoured (Lucia rule)
disc = 0
for ob in tgt_objs:
    if ob.type != 'ARMATURE':
        continue
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    for eb in ob.data.edit_bones:
        if eb.use_connect:
            eb.use_connect = False
            disc += 1
    bpy.ops.object.mode_set(mode='OBJECT')
    ob.select_set(False)
log("disconnected bones:", disc)

# ------------------------------------------------------------ UAL src
src_objs = import_gltf(UAL)
SRC = next(o for o in src_objs if o.type == 'ARMATURE')
all_actions = list(bpy.data.actions)
log("UAL rig:", SRC.name, len(SRC.data.bones), "bones;",
    len(all_actions), "actions")
CLIPS = [a.name for a in all_actions if a.name not in SKIP_CLIPS
         and not a.name.startswith("A_TPose")]
log("clips to bake:", len(CLIPS))

def rest_world(arm):
    return {b.name: (arm.matrix_world @ b.matrix_local).copy()
            for b in arm.data.bones}

src_rest = rest_world(SRC)
tgt_rest = rest_world(TGT)
SRC_REST_Q = {n: mm.decompose()[1] for n, mm in src_rest.items()}
TGT_REST_Q = {n: mm.decompose()[1] for n, mm in tgt_rest.items()}
missing = [(s, t) for s, ts in MAP.items() for t in ts
           if s not in src_rest or t not in tgt_rest]
if missing:
    raise SystemExit(f"mapping pairs missing: {missing}")
log("mapped target bones:", len(SRC_OF))

def bone_len(arm, n):
    return arm.data.bones[n].length
src_leg = bone_len(SRC, "DEF-thigh.L") + bone_len(SRC, "DEF-shin.L")
tgt_leg = bone_len(TGT, LEG_A) + bone_len(TGT, LEG_B)
trans_scale = tgt_leg / src_leg if src_leg else 1.0
log("leg ratio src %.3f tgt %.3f scale %.3f" % (src_leg, tgt_leg, trans_scale))

tgt_bones = list(TGT.data.bones)
depth = {}
def get_depth(b):
    if b.name not in depth:
        depth[b.name] = 0 if b.parent is None else get_depth(b.parent) + 1
    return depth[b.name]
ordered_tgt = sorted(tgt_bones, key=lambda b: get_depth(b))
parent_rel = {}
for b in tgt_bones:
    if b.parent:
        parent_rel[b.name] = b.parent.matrix_local.inverted() @ b.matrix_local

for pb in TGT.pose.bones:
    pb.rotation_mode = 'QUATERNION'

scene = bpy.context.scene
baked = {}
baked_actions = {}
src_swing = {}
for clip_name in CLIPS:
    action = bpy.data.actions.get(clip_name)
    SRC.animation_data_create()
    SRC.animation_data.action = action
    f0, f1 = int(action.frame_range[0]), int(action.frame_range[1])
    frames_arm = []
    frames_basis = []
    _sfirst, _smax = {}, 0.0
    for frame in range(f0, f1 + 1):
        scene.frame_set(frame)
        bpy.context.view_layer.update()
        src_pose = {pb.name: (SRC.matrix_world @ pb.matrix).copy()
                    for pb in SRC.pose.bones}
        src_pose_q = {n: mm.decompose()[1] for n, mm in src_pose.items()}
        for sn in MAP:
            q = src_pose_q[sn]
            if frame == f0:
                _sfirst[sn] = q
            else:
                d = _sfirst[sn].rotation_difference(q).angle
                d = min(d, abs(6.283185307 - d))
                _smax = max(_smax, d)
        arm_pose = {}
        basis = {}
        for b in ordered_tgt:
            t = b.name
            if t in SRC_OF:
                s = SRC_OF[t]
                q_des = (src_pose_q[s] @ SRC_REST_Q[s].inverted()) @ TGT_REST_Q[t]
                rot_m = q_des.to_matrix().to_4x4()
                if b.parent is None:
                    desired = rot_m
                    desired.translation = tgt_rest[t].translation
                else:
                    chain = arm_pose[b.parent.name] @ parent_rel[t]
                    desired = rot_m
                    desired.translation = TGT.matrix_world @ chain.translation
                if t == TRANSLATION_TARGET:
                    d = src_pose[TRANSLATION_SOURCE].translation - \
                        src_rest[TRANSLATION_SOURCE].translation
                    d = Vector((0.0, 0.0, d.z))  # vertical only, in-place
                    desired.translation = tgt_rest[t].translation + d * trans_scale
                arm_pose[t] = TGT.matrix_world.inverted() @ desired
            elif b.parent is None:
                arm_pose[t] = b.matrix_local.copy()
            else:
                arm_pose[t] = arm_pose[b.parent.name] @ parent_rel[t]
            if b.parent is None:
                basis[t] = b.matrix_local.inverted() @ arm_pose[t]
            else:
                basis[t] = (arm_pose[b.parent.name] @ parent_rel[t]).inverted() @ arm_pose[t]
        frames_arm.append(arm_pose)
        frames_basis.append(basis)
    src_swing[clip_name] = _smax
    new_action = bpy.data.actions.new(clip_name)
    TGT.animation_data_create()
    TGT.animation_data.action = new_action
    prev_q = {}
    for i, basis in enumerate(frames_basis):
        frame = f0 + i
        for t in SRC_OF:
            pb = TGT.pose.bones[t]
            pb.matrix_basis = basis[t]
            sc = pb.scale
            if max(abs(sc.x - 1.0), abs(sc.y - 1.0), abs(sc.z - 1.0)) > 1e-4:
                log(f"{clip_name}@{frame} {t}: NON-RIGID basis scale="
                    f"{tuple(round(v, 4) for v in sc)}")
            pb.keyframe_insert("location", frame=frame)
            q = pb.rotation_quaternion.copy()
            if t in prev_q and q.dot(prev_q[t]) < 0:
                pb.rotation_quaternion = -q
                q = -q
            prev_q[t] = q
            pb.keyframe_insert("rotation_quaternion", frame=frame)
    for track in TGT.animation_data.nla_tracks:
        track.mute = True
    worst = 0.0
    for i in sorted({0, len(frames_arm) // 2, len(frames_arm) - 1}):
        scene.frame_set(f0 + i)
        bpy.context.view_layer.update()
        for t in SRC_OF:
            err = (TGT.pose.bones[t].matrix - frames_arm[i][t])
            e = max(abs(v) for row in err for v in row)
            worst = max(worst, e)
    log(f"{clip_name}: evaluated-pose verification max error {worst:.2e}")
    if worst > 1e-4:
        raise SystemExit(f"EVALUATED POSE MISMATCH in {clip_name}: {worst}")
    baked[clip_name] = (f0, f1)
    baked_actions[clip_name] = new_action
    new_action.use_fake_user = True
    track = TGT.animation_data.nla_tracks.new()
    track.name = clip_name
    strip = track.strips.new(clip_name, f0, new_action)
    strip.extrapolation = 'NOTHING'
    track.mute = True
    log(f"baked {clip_name}: frames {f0}-{f1}, {len(SRC_OF)} bones keyed")
    TGT.animation_data.action = None
    for pb in TGT.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)

# ------------------------------------------------------------ export
for o in src_objs:
    bpy.data.objects.remove(o, do_unlink=True)
keep_actions = set(baked_actions.values())
for a in list(bpy.data.actions):
    if a not in keep_actions:
        bpy.data.actions.remove(a)
log("actions shipping:", len(baked))
for track in TGT.animation_data.nla_tracks:
    track.mute = True
for name, act in baked_actions.items():
    TGT.animation_data.action = act
    f0, f1 = baked[name]
    first, maxdev = {}, 0.0
    for f in range(f0, f1 + 1):
        scene.frame_set(f)
        bpy.context.view_layer.update()
        for pb in TGT.pose.bones:
            q = pb.matrix.to_quaternion()
            if f == f0:
                first[pb.name] = q
            else:
                d = first[pb.name].rotation_difference(q).angle
                d = min(d, abs(6.283185307 - d))
                if d > maxdev:
                    maxdev = d
    log(f"verify {name}: max bone swing {maxdev:.3f} rad over frames {f0}-{f1}")
    if maxdev < 0.02:
        # Some UAL clips are authored hold poses (e.g. Pistol_Aim_*):
        # static is faithful IF the source clip is static too. The
        # source swing was measured during phase-1 sampling (the SRC
        # rig and its actions are gone by export time).
        smax = src_swing.get(name, 0.0)
        log(f"verify {name}: source swing {smax:.3f} rad")
        if smax >= 0.02:
            raise SystemExit(f"BAKED ACTION {name} IS STATIC but source "
                             f"moves ({smax:.3f} rad) — aborting export")
        log(f"verify {name}: static on source too — faithful hold pose, keeping")
TGT.animation_data.action = None
for ob in tgt_objs:
    if ob.type == 'ARMATURE':
        for b in ob.data.bones:
            b.inherit_scale = 'FULL'
log("inherit_scale set to FULL on all target bones")
for track in TGT.animation_data.nla_tracks:
    track.mute = True
for pb in TGT.pose.bones:
    pb.matrix_basis = Matrix.Identity(4)
scene.frame_set(scene.frame_start)
bpy.context.view_layer.update()
bpy.ops.object.select_all(action='DESELECT')
for o in tgt_objs:
    o.select_set(True)
bpy.context.view_layer.objects.active = TGT
TGT.data.pose_position = 'POSE'
scene.frame_set(scene.frame_start)
bpy.ops.export_scene.gltf(
    filepath=OUT, export_format='GLB',
    use_selection=True,
    export_morph=True, export_morph_normal=True,
    export_skins=True,
    export_animations=True, export_animation_mode='NLA_TRACKS',
    export_optimize_animation_size=False,
    export_apply=False, export_extras=True, export_yup=True,
)
log("EXPORTED", OUT, os.path.getsize(OUT))
import struct as _struct
_d = open(OUT, 'rb').read()
(_l,) = _struct.unpack_from('<I', _d, 12)
_js = json.loads(_d[20:20 + _l])
_shipped = [a.get('name') for a in _js.get('animations', [])]
log("GLB animations:", len(_shipped))
if sorted(_shipped) != sorted(baked):
    raise SystemExit(f"ANIMATION EXPORT MISMATCH: shipped {sorted(_shipped)} "
                     f"vs baked {sorted(baked)}")
with open(os.path.join(WORK, "bake_log.json"), "w") as f:
    json.dump({"log": LOG, "baked": baked, "girl": GIRL}, f, indent=1)
print("BAKE DONE")
