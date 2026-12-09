import bpy, json
import numpy as np
from mathutils import Matrix, Vector, Quaternion

pass #
pass
TGT = bpy.data.objects["Lucia"]
cap = json.load(open("/home/hatch/workspace/xxxsl-game/defect-study/battle-fix/cap_fall28.json"))

def cols(pb):
    m = np.array(pb.matrix)[:3, :3]
    return np.linalg.norm(m, axis=0).round(3)

def reset():
    for pb in TGT.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    bpy.context.view_layer.update()

def apply(bn):
    pb = TGT.pose.bones[bn]
    pb.location = Vector(cap[bn]["loc"])
    pb.rotation_quaternion = Quaternion(cap[bn]["quat"])

reset()
print("baseline DEF-chest-1 cols:", cols(TGT.pose.bones["DEF-chest-1"]))
apply("DEF-chest")
bpy.context.view_layer.update()
print("A DEF-chest only -> chest-1:", cols(TGT.pose.bones["DEF-chest-1"]),
      "chest:", cols(TGT.pose.bones["DEF-chest"]))
reset()
apply("DEF-chest-1")
bpy.context.view_layer.update()
print("B chest-1 only -> chest-1:", cols(TGT.pose.bones["DEF-chest-1"]))
reset()
for bn in ("hip", "DEF-spine", "DEF-spine-1", "DEF-chest", "DEF-chest-1"):
    apply(bn)
bpy.context.view_layer.update()
print("C chain -> chest-1:", cols(TGT.pose.bones["DEF-chest-1"]),
      "neck:", cols(TGT.pose.bones["neck"]))
print("DONE")
