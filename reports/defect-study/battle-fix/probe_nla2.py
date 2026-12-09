import bpy
import numpy as np

bpy.ops.wm.open_mainfile(
    filepath="/home/hatch/workspace/xxxsl-game/defect-study/battle-fix/baked_scene.blend")
TGT = bpy.data.objects["Lucia"]
scene = bpy.context.scene

def colnorms(m):
    m = np.array(m)[:3, :3]
    return np.linalg.norm(m, axis=0).round(3)

def report(tag, f):
    scene.frame_set(f)
    bpy.context.view_layer.update()
    for bn in ("DEF-chest", "DEF-chest-1", "neck"):
        pb = TGT.pose.bones[bn]
        print(f"{tag}@{f} {bn}: basis cols={colnorms(pb.matrix_basis)} "
              f"global cols={colnorms(pb.matrix)} scale={tuple(round(v,3) for v in pb.scale)}")

# direct action
for track in TGT.animation_data.nla_tracks:
    track.mute = True
TGT.animation_data.action = bpy.data.actions["Fall"]
report("DIRECT", 28)
report("DIRECT", 0)
TGT.animation_data.action = None
# NLA only Fall
for track in TGT.animation_data.nla_tracks:
    track.mute = track.name != "Fall"
report("NLA", 28)
report("NLA", 0)
print("DONE")
