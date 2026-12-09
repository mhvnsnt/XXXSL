import bpy
import numpy as np

bpy.ops.wm.open_mainfile(
    filepath="/home/hatch/workspace/xxxsl-game/defect-study/texture-rerun/work/lucia-sk1p/lucia-sk1p.blend")
TGT = bpy.data.objects["Lucia"]
scene = bpy.context.scene

def cols(pb):
    m = np.array(pb.matrix)[:3, :3]
    return np.linalg.norm(m, axis=0).round(3)

def get_basis(act_name, bone, frame):
    act = bpy.data.actions[act_name]
    TGT.animation_data.action = act
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    pb = TGT.pose.bones[bone]
    out = (pb.location.copy(), pb.rotation_quaternion.copy())
    TGT.animation_data.action = None
    return out

# capture Fall@28 bases for the two chest bones from the BAKED scene
bpy.ops.wm.open_mainfile(
    filepath="/home/hatch/workspace/xxxsl-game/defect-study/battle-fix/baked_scene.blend")
TGT = bpy.data.objects["Lucia"]
scene = bpy.context.scene
for track in TGT.animation_data.nla_tracks:
    track.mute = True
TGT.animation_data.action = bpy.data.actions["Fall"]
scene.frame_set(28)
bpy.context.view_layer.update()
cap = {}
for bn in ("DEF-chest", "DEF-chest-1", "DEF-spine-1", "DEF-spine", "hip"):
    pb = TGT.pose.bones[bn]
    cap[bn] = (pb.location.copy(), pb.rotation_quaternion.copy())
TGT.animation_data.action = None
for pb in TGT.pose.bones:
    pb.matrix_basis = __import__("mathutils").Matrix.Identity(4)
scene.frame_set(0)
bpy.context.view_layer.update()
print("baseline DEF-chest-1 cols:", cols(TGT.pose.bones["DEF-chest-1"]))

# experiment A: only DEF-chest posed
pb = TGT.pose.bones["DEF-chest"]
pb.location, pb.rotation_quaternion = cap["DEF-chest"]
bpy.context.view_layer.update()
print("A: DEF-chest posed only -> DEF-chest-1 cols:",
      cols(TGT.pose.bones["DEF-chest-1"]), " DEF-chest cols:", cols(pb))
pb.matrix_basis = __import__("mathutils").Matrix.Identity(4)

# experiment B: only DEF-chest-1 posed
pb1 = TGT.pose.bones["DEF-chest-1"]
pb1.location, pb1.rotation_quaternion = cap["DEF-chest-1"]
bpy.context.view_layer.update()
print("B: DEF-chest-1 posed only -> DEF-chest-1 cols:", cols(pb1))
pb1.matrix_basis = __import__("mathutils").Matrix.Identity(4)

# experiment C: whole chain posed (spine..chest-1)
for bn in ("hip", "DEF-spine", "DEF-spine-1", "DEF-chest", "DEF-chest-1"):
    p = TGT.pose.bones[bn]
    p.location, p.rotation_quaternion = cap[bn]
bpy.context.view_layer.update()
print("C: chain posed -> DEF-chest-1 cols:", cols(TGT.pose.bones["DEF-chest-1"]))
print("DONE")
