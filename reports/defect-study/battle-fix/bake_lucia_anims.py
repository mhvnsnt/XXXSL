#!/usr/bin/env python3
"""
XXXSL battle fix — bake UAL1 clips onto Sk1p Lucia's MHX rig, properly.

Replaces the runtime bone-map retarget hack in team_battle.gd (name-mapped
tracks, hip track dropped) with real baked animation, using the pilot's
proven method (retarget_pilot.py): world-space delta transfer,
    W_tgt(t) = W_tgt_rest . (W_src_rest^-1 . W_src(t))
rests taken from edit-bone matrix_local, two-phase bake (sample all frames
first, then write keys with no depsgraph evaluation in between).

Adaptations for the MHX rig:
  * Her deform bones are constraint-driven in the authored file
    (COPY_TRANSFORMS from FK/IK control chains). Probe (probe3.py) proved
    evaluated rest matrices of every DEFORM bone are identical with
    constraints on vs muted (only IK pole/link helpers differ, <=0.085 rad,
    none of them deform bones). So: mute all constraints on her armature
    and key the deform bones directly.
  * Unmapped target bones follow their parent rigidly (identity basis),
    computed through the full hierarchy, so chains passing through
    unmapped helpers (arm_parent, leg_parent, tarsal...) stay consistent.
  * Hip translation: world-space delta, horizontal components zeroed
    (the game root moves her; clips are in-place), vertical kept and
    scaled by the leg-length ratio.
  * Trunk/neck: her chain has one more segment than UAL's; the extra
    bones share the neighbouring source delta (world-delta is absolute,
    sharing does not compound).

Run:
  blender -b <lucia work blend> -noaudio --python bake_lucia_anims.py -- \
      --ual <UAL1_Standard.glb> --out <out.glb> --workdir <dir>
Never saves the .blend.
"""
import bpy, json, math, os, sys
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index("--") + 1:]
def arg(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default
UAL = arg("--ual")
OUT = arg("--out")
WORK = arg("--workdir", ".")
os.makedirs(WORK, exist_ok=True)
LOG = []
def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s)
    print("BAKE:", s, flush=True)

KEEP_MESHES = [" Mesh", " Eyelashes", "Genesis 8 Female Eyelashes", " Hair Mesh"]
KEEP_ARMATURES = ["Lucia", "Hair_Rig"]

CLIPS = [  # (UAL action name, baked action name)
    ("Idle_Loop", "Idle"),
    ("Walk_Loop", "Walk"),
    ("Jog_Fwd_Loop", "Jog_Fwd"),
    ("Hit_Chest", "Hit_Chest"),
    ("Sprint_Loop", "Run"),
    ("Death01", "Fall"),
]

# source (UAL Rigify DEF-) -> [target bones on Lucia MHX rig]
MAP = {
    "DEF-hips": ["hip"],
    "DEF-spine.001": ["DEF-spine"],
    "DEF-spine.002": ["DEF-spine-1"],
    "DEF-spine.003": ["DEF-chest", "DEF-chest-1"],
    "DEF-neck": ["neck", "neck-1"],
    "DEF-head": ["head"],
}
for s in ("L", "R"):
    MAP[f"DEF-shoulder.{s}"] = [f"clavicle.{s}"]
    MAP[f"DEF-upper_arm.{s}"] = [f"upper_arm.{s}"]
    MAP[f"DEF-forearm.{s}"] = [f"forearm.{s}"]
    MAP[f"DEF-hand.{s}"] = [f"hand.{s}"]
    for f in ("f_index", "f_middle", "f_ring", "f_pinky", "thumb"):
        for seg in ("01", "02", "03"):
            MAP[f"DEF-{f}.{seg}.{s}"] = [f"{f}.{seg}.{s}"]
    MAP[f"DEF-thigh.{s}"] = [f"thigh.{s}"]
    MAP[f"DEF-shin.{s}"] = [f"shin.{s}"]
    MAP[f"DEF-foot.{s}"] = [f"foot.{s}", f"tarsal.{s}"]
    MAP[f"DEF-toe.{s}"] = [f"toe.{s}"]
SRC_OF = {}
for src, tgts in MAP.items():
    for t in tgts:
        SRC_OF[t] = src
TRANSLATION_TARGET = "hip"
TRANSLATION_SOURCE = "DEF-hips"

TGT = bpy.data.objects["Lucia"]

# ---------------------------------------------------------- preservation
def snapshot(arm, meshes):
    return {
        "bones": [{"name": b.name, "parent": b.parent.name if b.parent else None}
                  for b in arm.data.bones],
        "meshes": [{"name": m.name, "verts": len(m.data.vertices),
                    "shape_keys": ([kb.name for kb in m.data.shape_keys.key_blocks]
                                   if m.data.shape_keys else [])}
                   for m in meshes],
    }

tgt_meshes = [bpy.data.objects[n] for n in KEEP_MESHES]
baseline = snapshot(TGT, tgt_meshes)
with open(os.path.join(WORK, "baseline_blender.json"), "w") as f:
    json.dump(baseline, f, indent=1)
log("baseline:", len(baseline["bones"]), "bones,",
    sum(len(m["shape_keys"]) - 1 for m in baseline["meshes"] if m["shape_keys"]),
    "shape keys (excl basis)")

# ---------------------------------------------------------- D0 deletion
keep_set = set(KEEP_MESHES) | set(KEEP_ARMATURES)
deleted = []
for ob in list(bpy.data.objects):
    if ob.name not in keep_set:
        deleted.append(ob.name)
        bpy.data.objects.remove(ob, do_unlink=True)
log("deleted", len(deleted), "non-keep objects")

# ------------------------------------------------- strip ALL constraints
# Muting is NOT enough on this MHX rig: the constraint .mute flags are
# DRIVEN (drivers evaluate mute = not(rig property)), so "muted"
# constraints come back live at evaluation time. A live STRETCH_TO on
# DEF-chest-1 (volume-preserving Y-stretch toward the 'chest-1'
# helper) is what sheared her evaluated globals (0.48/4.36/0.48) and
# poisoned every export attempt. This is a disposable bake copy and
# the GLB carries no constraints — remove them outright, together
# with the drivers that referenced them.
removed = 0
for pb in TGT.pose.bones:
    for c in list(pb.constraints):
        pb.constraints.remove(c)
        removed += 1
ad = TGT.animation_data
drv_removed = 0
if ad:
    for fc in list(ad.drivers):
        if ".constraints" in fc.data_path:
            ad.drivers.remove(fc)
            drv_removed += 1
hair = bpy.data.objects["Hair_Rig"]
for pb in hair.pose.bones:
    for c in list(pb.constraints):
        pb.constraints.remove(c)
        removed += 1
log(f"removed {removed} constraints + {drv_removed} constraint drivers "
    "(driven mute switches made mute-based disabling unreliable)")
# Connected bones (22 on this rig: toes, forearms + helpers) have
# their pose LOCATION silently ignored by Blender — the head is
# pinned to the parent's tail — so a retarget basis location for
# them vanishes at evaluation (toe.R was off by 0.34). Disconnect
# every bone in the bake copy: head/tail (and therefore every rest
# matrix) are unchanged; only pose-location semantics change.
disc = 0
for arm_obj in (TGT, bpy.data.objects["Hair_Rig"]):
    bpy.context.view_layer.objects.active = arm_obj
    arm_obj.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    for eb in arm_obj.data.edit_bones:
        if eb.use_connect:
            eb.use_connect = False
            disc += 1
    bpy.ops.object.mode_set(mode='OBJECT')
    arm_obj.select_set(False)
log(f"disconnected {disc} connected bones")

# ---------------------------------------------------------- import UAL
before = set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=UAL)
src_objs = [o for o in bpy.data.objects if o not in before]
SRC = next(o for o in src_objs if o.type == 'ARMATURE')
log("UAL rig:", SRC.name, len(SRC.data.bones), "bones; actions:",
    [a.name for a in bpy.data.actions])

def find_action(name):
    a = bpy.data.actions.get(name)
    if a:
        return a
    cands = [x for x in bpy.data.actions if x.name.startswith(name)]
    return cands[0] if cands else None

# ---------------------------------------------------------- rests (world)
def rest_world(arm):
    return {b.name: (arm.matrix_world @ b.matrix_local).copy() for b in arm.data.bones}

src_rest = rest_world(SRC)
tgt_rest = rest_world(TGT)
SRC_REST_Q = {n: m.decompose()[1] for n, m in src_rest.items()}
TGT_REST_Q = {n: m.decompose()[1] for n, m in tgt_rest.items()}
missing = [(s, t) for s, ts in MAP.items() for t in ts
           if s not in src_rest or t not in tgt_rest]
if missing:
    raise SystemExit(f"mapping pairs missing: {missing}")

def bone_len(arm, n):
    return arm.data.bones[n].length
src_leg = bone_len(SRC, "DEF-thigh.L") + bone_len(SRC, "DEF-shin.L")
tgt_leg = bone_len(TGT, "thigh.L") + bone_len(TGT, "shin.L")
trans_scale = tgt_leg / src_leg if src_leg else 1.0
log("leg ratio src %.3f tgt %.3f scale %.3f" % (src_leg, tgt_leg, trans_scale))

# target hierarchy, parents first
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
for src_name, out_name in CLIPS:
    action = find_action(src_name)
    if action is None:
        log("!! clip not found:", src_name)
        continue
    SRC.animation_data_create()
    SRC.animation_data.action = action
    f0, f1 = int(action.frame_range[0]), int(action.frame_range[1])
    # ---- phase 1: sample
    frames_arm = []
    frames_basis = []
    hip_drift = []
    for frame in range(f0, f1 + 1):
        scene.frame_set(frame)
        bpy.context.view_layer.update()
        src_pose = {pb.name: (SRC.matrix_world @ pb.matrix).copy()
                    for pb in SRC.pose.bones}
        # ROTATION-ONLY world-frame delta transfer, composed down the
        # target hierarchy so every bone head stays attached to its
        # parent. Run 14 used the full-matrix rest-frame delta
        # (tgt_rest @ (src_rest^-1 @ src_pose)) per bone independently:
        # for distal bones (toe, forearm, hand, fingers) that delta's
        # translation encodes the SOURCE bone head's whole trajectory
        # in source-rest axes, so applying it to the target rest global
        # tore the bone off its parent chain (toe.R landed 0.85 m from
        # its foot; forearms planked across the body) while still
        # passing self-consistency checks. Rotations transfer; heads
        # come from the chain.
        src_pose_q = {n: m.decompose()[1] for n, m in src_pose.items()}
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
                    d = src_pose[TRANSLATION_SOURCE].translation - src_rest[TRANSLATION_SOURCE].translation
                    d = Vector((0.0, 0.0, d.z))  # vertical only, in-place
                    desired.translation = tgt_rest[t].translation + d * trans_scale
                    hip_drift.append(tuple(src_pose[TRANSLATION_SOURCE].translation))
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
    if hip_drift:
        xs = [p[0] for p in hip_drift]; ys = [p[1] for p in hip_drift]; zs = [p[2] for p in hip_drift]
        log(f"{out_name}: src hip drift x[{min(xs):.3f},{max(xs):.3f}] y[{min(ys):.3f},{max(ys):.3f}] z[{min(zs):.3f},{max(zs):.3f}] (horizontal zeroed, z kept)")
    # ---- phase 2: analytic basis keys (no evaluation is read back,
    # so nothing can contaminate them). With every constraint REMOVED
    # (above), Blender's pose composition is the pure
    # parent @ rest-local @ basis the basis was solved from — the
    # evaluated-pose verification after keying proves it per clip.
    new_action = bpy.data.actions.new(out_name)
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
                log(f"{out_name}@{frame} {t}: NON-RIGID basis, "
                    f"decomposed scale={tuple(round(v, 4) for v in sc)}")
            pb.keyframe_insert("location", frame=frame)
            q = pb.rotation_quaternion.copy()
            if t in prev_q and q.dot(prev_q[t]) < 0:
                pb.rotation_quaternion = -q
                q = -q
            prev_q[t] = q
            pb.keyframe_insert("rotation_quaternion", frame=frame)
    # ---- evaluated-pose verification: the baked action, played back
    # by Blender itself, must reproduce the desired armature-space
    # globals. This is the check whose absence let the STRETCH_TO
    # shear ship in earlier attempts.
    for track in TGT.animation_data.nla_tracks:
        track.mute = True
    worst = 0.0
    bone_err = {}
    for i in sorted({0, len(frames_arm) // 2, len(frames_arm) - 1}):
        scene.frame_set(f0 + i)
        bpy.context.view_layer.update()
        for t in SRC_OF:
            err = (TGT.pose.bones[t].matrix - frames_arm[i][t])
            e = max(abs(v) for row in err for v in row)
            bone_err[t] = max(bone_err.get(t, 0.0), e)
            worst = max(worst, e)
    top = sorted(bone_err.items(), key=lambda kv: -kv[1])[:6]
    log(f"{out_name}: evaluated-pose verification max error {worst:.2e} "
        f"worst bones: {[(t, round(e, 4)) for t, e in top]}")
    if worst > 1e-4:
        raise SystemExit(f"EVALUATED POSE MISMATCH in {out_name}: {worst}")
    baked[out_name] = (f0, f1)
    baked_actions[out_name] = new_action
    new_action.use_fake_user = True
    # Blender 5.0's ACTIONS export mode only ships assigned actions;
    # park every baked clip on its own NLA track and export NLA_TRACKS
    # (the exporter isolates each track into a separate animation).
    track = TGT.animation_data.nla_tracks.new()
    track.name = out_name
    strip = track.strips.new(out_name, f0, new_action)
    strip.extrapolation = 'NOTHING'
    track.mute = True  # stays muted until the exporter solos it
    log(f"baked {out_name} from {src_name}: frames {f0}-{f1}, {len(SRC_OF)} bones keyed")
    # reset pose before next clip
    TGT.animation_data.action = None
    for pb in TGT.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)

# ---------------------------------------------------------- export
for o in src_objs:
    bpy.data.objects.remove(o, do_unlink=True)
# Keep by OBJECT identity, never by name: a baked action whose output
# name collides with a source action (Hit_Chest) gets suffix '.001' and
# a name-based keep would delete the bake and keep the source instead.
keep_actions = set(baked_actions.values())
for a in list(bpy.data.actions):
    if a not in keep_actions:
        bpy.data.actions.remove(a)
log("actions shipping:", sorted(baked))
# Verify each baked action actually moves the target rig before export.
for track in TGT.animation_data.nla_tracks:
    track.mute = True
for out_name, act in baked_actions.items():
    TGT.animation_data.action = act
    f0, f1 = baked[out_name]
    first, maxdev = {}, 0.0
    for f in range(f0, f1 + 1):
        bpy.context.scene.frame_set(f)
        bpy.context.view_layer.update()
        for pb in TGT.pose.bones:
            q = pb.matrix.to_quaternion()
            if f == f0:
                first[pb.name] = q
            else:
                d = first[pb.name].rotation_difference(q).angle
                d = min(d, abs(6.283185307 - d))  # quaternion double-cover
                if d > maxdev:
                    maxdev = d
    log(f"verify {out_name}: max bone swing {maxdev:.3f} rad over frames {f0}-{f1}")
    if maxdev < 0.02:
        raise SystemExit(f"BAKED ACTION {out_name} IS STATIC — aborting export")
TGT.animation_data.action = None
# MHX bones ship inherit_scale='NONE': Blender counter-scales their
# evaluated globals (shear in the bone matrix, cancelled again by
# children using the same convention). The glTF exporter decomposes
# parent^-1 x global into TRS, which bakes that shear in as bogus
# non-uniform scale — and engines compose TRS naively, so the head /
# hair subtree explodes (Fall DEF-chest-1 scale hit 0.48/4.36/0.48).
# Switch every bone to FULL inherit scale for the export: evaluated
# globals become plain rigid compositions. Rest/bind data does not
# depend on inherit_scale, so binds stay identical (verified after).
for arm_obj in (TGT, bpy.data.objects["Hair_Rig"]):
    for b in arm_obj.data.bones:
        b.inherit_scale = 'FULL'
log("inherit_scale set to FULL on all bones of both armatures")
# ORDER MATTERS (bisected 2026-12-08): mute the NLA tracks FIRST.
# Animation evaluation writes fcurve values INTO the pose-bone
# properties, and a frame update with live tracks rewrites them with
# the blended pose; muting afterwards does not clear them, and the
# exporter's bind-pose gathering then reads the posed state (the
# bone-parented Hair_Rig inherits the displacement — hair IBMs shift).
for track in TGT.animation_data.nla_tracks:
    track.mute = True
for pb in TGT.pose.bones:
    pb.matrix_basis = Matrix.Identity(4)
bpy.context.scene.frame_set(bpy.context.scene.frame_start)
bpy.context.view_layer.update()
bpy.ops.object.select_all(action='DESELECT')
for name in KEEP_MESHES + KEEP_ARMATURES:
    bpy.data.objects[name].select_set(True)
bpy.context.view_layer.objects.active = TGT
TGT.data.pose_position = 'POSE'
scene.frame_set(scene.frame_start)
bpy.ops.wm.save_as_mainfile(
    filepath=os.path.join(WORK, "baked_scene.blend"), check_existing=False)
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
# self-check: the GLB must actually carry the baked animations
import struct as _struct
_d = open(OUT, 'rb').read()
(_l,) = _struct.unpack_from('<I', _d, 12)
_js = json.loads(_d[20:20 + _l])
_shipped = [a.get('name') for a in _js.get('animations', [])]
log("GLB animations:", _shipped)
if sorted(_shipped) != sorted(baked):
    raise SystemExit(f"ANIMATION EXPORT MISMATCH: shipped {_shipped} vs baked {sorted(baked)}")
with open(os.path.join(WORK, "bake_log.json"), "w") as f:
    json.dump({"log": LOG, "baked": baked}, f, indent=1)
print("BAKE DONE")
