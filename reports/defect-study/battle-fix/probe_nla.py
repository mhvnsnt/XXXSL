import bpy
import numpy as np

bpy.ops.wm.open_mainfile(
    filepath="/home/hatch/workspace/xxxsl-game/defect-study/battle-fix/baked_scene.blend")
TGT = bpy.data.objects["Lucia"]
scene = bpy.context.scene

def local_scale(bone_name):
    pb = TGT.pose.bones[bone_name]
    parent = pb.parent
    if parent is None:
        m = np.array(pb.matrix)
    else:
        m = np.array(parent.matrix.inverted() @ pb.matrix)
    # column lengths of the 3x3 = scale if rotation is orthonormal
    return np.linalg.norm(m[:3, :3], axis=0).round(3), round(float(np.linalg.det(m[:3, :3])), 3)

# Mode 1: NLA with only the Fall track unmuted (exporter-like)
TGT.animation_data.action = None
for track in TGT.animation_data.nla_tracks:
    track.mute = track.name != "Fall"
for f in (0, 10, 19, 28, 40, 57):
    scene.frame_set(f)
    bpy.context.view_layer.update()
    print("NLA-only-Fall frame", f, "DEF-chest-1 local col-scales/det:",
          local_scale("DEF-chest-1"), " neck:", local_scale("neck"))

# Mode 2: solo the Fall track
for track in TGT.animation_data.nla_tracks:
    track.mute = False
    track.is_solo_active = track.name == "Fall"
for f in (19, 28):
    scene.frame_set(f)
    bpy.context.view_layer.update()
    print("NLA-solo-Fall frame", f, "DEF-chest-1:", local_scale("DEF-chest-1"))
for track in TGT.animation_data.nla_tracks:
    track.is_solo_active = False
print("PROBE DONE")
