import bpy
import numpy as np

bpy.ops.wm.open_mainfile(
    filepath="/home/hatch/workspace/xxxsl-game/defect-study/battle-fix/baked_scene.blend")
TGT = bpy.data.objects["Lucia"]
scene = bpy.context.scene
for track in TGT.animation_data.nla_tracks:
    track.mute = True
TGT.animation_data.action = bpy.data.actions["Fall"]
scene.frame_set(28)
bpy.context.view_layer.update()

def cols(m):
    m = np.array(m)[:3, :3]
    return np.linalg.norm(m, axis=0).round(3)

for bn in ("DEF-chest-1", "neck", "DEF-chest", "clavicle.L"):
    pb = TGT.pose.bones[bn]
    bone = pb.bone
    print(bn, "parent:", pb.parent.name if pb.parent else None,
          "inherit_scale:", bone.inherit_scale,
          "use_inherit_rotation:", bone.use_inherit_rotation,
          "connected:", bone.use_connect)
    P = np.array(pb.parent.matrix) if pb.parent else np.eye(4)
    L = np.array(pb.parent.bone.matrix_local.inverted() @ bone.matrix_local) if pb.parent else np.array(bone.matrix_local)
    B = np.array(pb.matrix_basis)
    pred = P @ L @ B
    act = np.array(pb.matrix)
    print("   pred cols:", cols(pred), " actual cols:", cols(act))
    R = np.linalg.inv(pred) @ act
    print("   residual R (pred^-1 @ actual):\n", np.round(R, 3))
    print("   bone.matrix_local cols:", cols(bone.matrix_local),
          " rest_armature cols:", cols(np.array(TGT.matrix_world.inverted())[:3, :3] if False else bone.matrix_local))
print("DONE")
