import bpy, sys
from mathutils import Matrix, Vector

# working blend is the startup file (passed with -b)
TGT = bpy.data.objects["Lucia"]
for pb in TGT.pose.bones:
    for c in list(pb.constraints):
        pb.constraints.remove(c)
    pb.rotation_mode = 'QUATERNION'

bpy.ops.import_scene.gltf(
    filepath="/home/hatch/workspace/xxxsl-game/siren_league_game/modules/fighter3d/assets/animations/UAL1_Standard.glb")
SRC = bpy.data.objects["Rig"]
scene = bpy.context.scene

MAP = {"DEF-hips": "hip", "DEF-thigh.R": "thigh.R", "DEF-shin.R": "shin.R",
       "DEF-foot.R": "foot.R", "DEF-toe.R": "toe.R"}
# tarsal.R follows DEF-foot.R
EXTRA = {"tarsal.R": "DEF-foot.R"}

def rest_world(arm):
    return {b.name: (arm.matrix_world @ b.matrix_local).copy() for b in arm.data.bones}

src_rest = rest_world(SRC)
tgt_rest = rest_world(TGT)

act = bpy.data.actions["Idle_Loop"]
SRC.animation_data_create()
SRC.animation_data.action = act
FRAME = 30
scene.frame_set(FRAME)
bpy.context.view_layer.update()
src_pose = {pb.name: (SRC.matrix_world @ pb.matrix).copy() for pb in SRC.pose.bones}
delta = {s: src_rest[s].inverted() @ src_pose[s] for s in MAP.values().__class__ and set(list(MAP.keys()) + list(EXTRA.values()))}

tgt_bones = list(TGT.data.bones)
depth = {}
def gd(b):
    if b.name not in depth:
        depth[b.name] = 0 if b.parent is None else gd(b.parent) + 1
    return depth[b.name]
ordered = sorted(tgt_bones, key=lambda b: gd(b))
parent_rel = {b.name: b.parent.matrix_local.inverted() @ b.matrix_local
              for b in tgt_bones if b.parent}
SRC_OF = {}
for s, t in MAP.items():
    SRC_OF[t] = s
for t, s in EXTRA.items():
    SRC_OF[t] = s

arm_pose, basis = {}, {}
for b in ordered:
    t = b.name
    if t in SRC_OF:
        arm_pose[t] = TGT.matrix_world.inverted() @ (tgt_rest[t] @ delta[SRC_OF[t]])
    elif b.parent is None:
        arm_pose[t] = b.matrix_local.copy()
    else:
        arm_pose[t] = arm_pose[b.parent.name] @ parent_rel[t]
    if b.parent is None:
        basis[t] = b.matrix_local.inverted() @ arm_pose[t]
    else:
        basis[t] = (arm_pose[b.parent.name] @ parent_rel[t]).inverted() @ arm_pose[t]

CHAIN = ["hip", "leg_parent.R", "thigh.R", "shin.R", "foot.R", "tarsal.R", "toe.R"]
new_action = bpy.data.actions.new("TestIdle")
TGT.animation_data_create()
TGT.animation_data.action = new_action
for t in SRC_OF:
    pb = TGT.pose.bones[t]
    pb.matrix_basis = basis[t]
    pb.keyframe_insert("location", frame=FRAME)
    pb.keyframe_insert("rotation_quaternion", frame=FRAME)
scene.frame_set(FRAME)
bpy.context.view_layer.update()
for t in CHAIN:
    pb = TGT.pose.bones[t]
    err = pb.matrix - arm_pose[t]
    e = max(abs(v) for row in err for v in row)
    print(f"CHAIN {t}: evaluated-vs-desired max err {e:.4f} keyed={t in SRC_OF} parent={pb.parent.name if pb.parent else None}")
print("DONE")

print("=== toe.R deep dive ===")
pb = TGT.pose.bones["toe.R"]
par = TGT.pose.bones["tarsal.R"]
local_eval = par.matrix.inverted() @ pb.matrix
print("desired basis:\n", basis["toe.R"])
print("evaluated local (parent^-1 @ global):\n", local_eval)
print("pb.scale:", tuple(pb.scale), "pb.location:", tuple(pb.location), "pb.quat:", tuple(round(v,4) for v in pb.rotation_quaternion))
# what the action actually holds for toe.R at frame 30
act2 = bpy.data.actions["TestIdle"]
def curves_of(act):
    out=[]
    try:
        out=list(act.fcurves)
    except Exception:
        pass
    if not out:
        for layer in act.layers:
            for strip in layer.strips:
                cb = strip.channelbag(act.slots[0]) if act.slots else strip.channelbag
                if cb: out.extend(list(cb.fcurves))
    return out
for fc in curves_of(act2):
    if '"toe.R"' in fc.data_path:
        vals=[(kp.co.x, round(kp.co.y,4)) for kp in fc.keyframe_points]
        print("fcurve", fc.data_path, fc.array_index, vals)
print("basis loc:", tuple(round(v,4) for v in basis["toe.R"].translation))
dq = basis["toe.R"].to_quaternion()
print("basis quat:", tuple(round(v,4) for v in dq))

print("=== composition test toe.R ===")
L = parent_rel["toe.R"]
comp = arm_pose["tarsal.R"] @ L @ basis["toe.R"]
def mx_err(a, b):
    d = a - b
    return max(abs(v) for row in d for v in row)
print("arm_pose[tarsal] @ L @ basis  vs arm_pose[toe]:", mx_err(comp, arm_pose["toe.R"]))
eval_comp = TGT.pose.bones["tarsal.R"].matrix @ L @ basis["toe.R"]
print("eval_tarsal @ L @ basis vs pb.matrix[toe]:", mx_err(eval_comp, pb.matrix))
print("eval_tarsal @ L @ basis vs arm_pose[toe]:", mx_err(eval_comp, arm_pose["toe.R"]))
print("L translation:", tuple(round(v,4) for v in L.translation), " L det:", round(L.determinant(),4))
print("arm_pose[toe] translation:", tuple(round(v,4) for v in arm_pose["toe.R"].translation))
print("pb.matrix[toe] translation:", tuple(round(v,4) for v in pb.matrix.translation))

print("=== staleness test ===")
bpy.context.view_layer.update()
bpy.context.view_layer.update()
pb2 = TGT.pose.bones["toe.R"]
err = pb2.matrix - arm_pose["toe.R"]
print("after 2 more updates, toe.R err:", max(abs(v) for row in err for v in row))
dg = bpy.context.evaluated_depsgraph_get()
TGT_eval = TGT.evaluated_get(dg)
pb3 = TGT_eval.pose.bones["toe.R"]
err = pb3.matrix - arm_pose["toe.R"]
print("depsgraph-evaluated toe.R err:", max(abs(v) for row in err for v in row))
print("toe.R bone parent:", TGT.data.bones["toe.R"].parent.name if TGT.data.bones["toe.R"].parent else None)
print("toe.R use_inherit_rotation:", TGT.data.bones["toe.R"].use_inherit_rotation, "inherit_scale:", TGT.data.bones["toe.R"].inherit_scale)
print("tarsal.R matrix_basis now:", [tuple(round(v,3) for v in row) for row in TGT.pose.bones["tarsal.R"].matrix_basis])
