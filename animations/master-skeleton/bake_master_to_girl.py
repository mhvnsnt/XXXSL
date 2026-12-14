#!/usr/bin/env python3
"""
XXXSL master-skeleton bake — Quaternius UAL master clips onto a girl's own rig.
(Copy of per-girl-bake/bake_girl_anims.py; only change: table B is
loaded from --map JSON and the body armature is picked by its bones.)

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
# Mapping table B comes from maps/<girl>.json (build_maps.py). Master =
# the Quaternius UAL rig. The girl keeps her whole own rig: bones not in
# the table are never touched, renamed or deleted.
MAPFILE = arg("--map")
_mj = json.load(open(MAPFILE))
MAP = _mj["map"]
TRANSLATION_TARGET, LEG_A, LEG_B = _mj["translation_target"], _mj["leg_a"], _mj["leg_b"]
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
TGT = max((o for o in tgt_objs if o.type == 'ARMATURE'),
          key=lambda o: (TRANSLATION_TARGET in o.data.bones, len(o.data.bones)))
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
# the girl's OWN animations (shipped inside her file) are kept untouched
# and never re-baked; a UAL clip that would land on the same in-engine
# name (Godot strips a _Loop suffix) is skipped so hers wins (Marq: keep
# every animation the character comes with).
OWN_ACTIONS = list(bpy.data.actions)
def _engine_name(n):
    return n[:-5] if n.lower().endswith("_loop") else n
OWN_NAMES = {_engine_name(a.name) for a in OWN_ACTIONS}
log("own animations kept:", len(OWN_ACTIONS), sorted(a.name for a in OWN_ACTIONS))
src_objs = import_gltf(UAL)
SRC = next(o for o in src_objs if o.type == 'ARMATURE')
all_actions = list(bpy.data.actions)
log("UAL rig:", SRC.name, len(SRC.data.bones), "bones;",
    len(all_actions), "actions")
CLIPS = [a.name for a in all_actions if a not in OWN_ACTIONS
         and _engine_name(a.name) not in OWN_NAMES
         and a.name not in SKIP_CLIPS
         and not a.name.startswith("A_TPose")]
_only = arg("--clips")
if _only:
    CLIPS = [c for c in CLIPS if c in _only.split(",")]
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
# Rigs exported in centimetres carry a scaled armature object (e.g. 0.01).
# Compare legs in world units and keep that object scale out of the bones.
WS_S = SRC.matrix_world.to_scale().x
WS_T = TGT.matrix_world.to_scale().x
src_leg *= WS_S
tgt_leg *= WS_T
log("armature world scale src %.4f tgt %.4f" % (WS_S, WS_T))
# Hip translation scale = ratio of rest hip HEIGHT above the lowest bone
# head (feet/toes), in world units. Bone .length is unreliable on DAZ/CC
# and cm rigs (tails point anywhere), which over- or under-scaled the
# hips (Marisa sank and floated, Midna/Laura barely bobbed).
def _hip_height(arm, hip):
    zs = [(arm.matrix_world @ b.head_local).z for b in arm.data.bones]
    return (arm.matrix_world @ arm.data.bones[hip].head_local).z - min(zs)
src_hh = _hip_height(SRC, TRANSLATION_SOURCE)
tgt_hh = _hip_height(TGT, TRANSLATION_TARGET)
trans_scale = tgt_hh / src_hh if src_hh > 1e-6 else 1.0
log("leg (bone length) src %.3f tgt %.3f" % (src_leg, tgt_leg))
log("hip height src %.3f tgt %.3f -> translation scale %.3f" % (src_hh, tgt_hh, trans_scale))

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
                rot_m = q_des.to_matrix().to_4x4() @ Matrix.Scale(WS_T, 4)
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
            # rotation part absolute; translation relative to the rig's own
            # leg length in armature units (float32 precision on cm rigs)
            e_rot = max(abs(err[r][c]) for r in range(3) for c in range(3))
            e_tr = max(abs(err[r][3]) for r in range(3)) / max(1.0, tgt_leg / WS_T)
            e = max(e_rot, e_tr)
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
keep_actions = set(baked_actions.values()) | set(OWN_ACTIONS)
for a in list(bpy.data.actions):
    if a not in keep_actions:
        bpy.data.actions.remove(a)
for _n, _a in baked_actions.items():
    _a.name = _n  # drop the .001 Blender added while the UAL copy existed
log("actions shipping:", len(baked), "baked +", len(OWN_ACTIONS), "own")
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
    export_animations=True, export_animation_mode=arg("--anim-mode", 'NLA_TRACKS'),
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
_expect = sorted(list(baked) + [a.name for a in OWN_ACTIONS])
if sorted(_shipped) != _expect:
    raise SystemExit(f"ANIMATION EXPORT MISMATCH: shipped {sorted(_shipped)} "
                     f"vs expected {_expect}")
with open(os.path.join(WORK, "bake_log.json"), "w") as f:
    json.dump({"log": LOG, "baked": baked, "girl": GIRL}, f, indent=1)
print("BAKE DONE")
