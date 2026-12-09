"""Compare, for toe.R at Jog_Fwd frame 8: the GLB channel local vs
Blender's own local decompositions (L@basis, basis, evaluated local).
Run: blender -b baked_scene.blend --python probe_toe_local.py"""
import bpy
from mathutils import Matrix, Vector

scn = bpy.context.scene
TGT = bpy.data.objects["Lucia"]
for track in list(TGT.animation_data.nla_tracks):
    TGT.animation_data.nla_tracks.remove(track)
act = bpy.data.actions["Jog_Fwd"]
TGT.animation_data.action = act
scn.frame_set(8)
dg = bpy.context.evaluated_depsgraph_get()
ev = TGT.evaluated_get(dg)

for name in ("toe.R", "tarsal.R", "forearm.R"):
    pb = ev.pose.bones[name]
    par = pb.parent
    eval_local = par.matrix.inverted() @ pb.matrix
    bone = TGT.data.bones[name]
    L = bone.parent.matrix_local.inverted() @ bone.matrix_local
    basis = Matrix.Translation(pb.location) @ pb.rotation_quaternion.to_matrix().to_4x4()
    print(f"--- {name} frame 8")
    print(" evaluated local T:", tuple(round(v, 3) for v in eval_local.to_translation()))
    print(" L@basis      T:", tuple(round(v, 3) for v in (L @ basis).to_translation()))
    print(" basis        T:", tuple(round(v, 3) for v in basis.to_translation()))
    print(" pb.matrix    T:", tuple(round(v, 3) for v in pb.matrix.to_translation()))
    print(" rest local T :", tuple(round(v, 3) for v in L.to_translation()))
    el = eval_local.to_quaternion()
    lb = (L @ basis).to_quaternion()
    print(" evaluated local Q:", tuple(round(v, 3) for v in (el.x, el.y, el.z, el.w)))
    print(" L@basis      Q:", tuple(round(v, 3) for v in (lb.x, lb.y, lb.z, lb.w)))
