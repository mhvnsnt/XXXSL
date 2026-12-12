import bpy, os, math
from mathutils import Vector
BASE=os.path.expanduser('~/workspace/xxxsl-base-default-law/files')
def load(name):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=os.path.join(BASE,name)); bpy.context.view_layer.update()
def evalverts(o):
    dg=bpy.context.evaluated_depsgraph_get(); eo=o.evaluated_get(dg); em=eo.to_mesh()
    ws=[eo.matrix_world @ v.co for v in em.vertices]; eo.to_mesh_clear(); return ws
def slices(label,ws):
    print(label)
    for z in [0.05,0.1,0.3,0.5,0.7,0.85,0.95,1.05,1.15,1.25,1.35,1.45,1.55,1.65,1.75]:
        pts=[p for p in ws if abs(p.z-z)<0.025 and abs(p.x)<0.35]
        if pts:
            print(f" z={z:.2f} n={len(pts)} x[{min(p.x for p in pts):.3f},{max(p.x for p in pts):.3f}] y[{min(p.y for p in pts):.3f},{max(p.y for p in pts):.3f}]")
load('dani_vega.glb')
for o in bpy.context.scene.objects:
    if o.type=='ARMATURE':
        for bn in ['hip','pelvis','upper_arm.L','upper_arm.R','thigh.L','head','neck']:
            if bn in o.pose.bones:
                pb=o.pose.bones[bn]; print('DANI POSE',bn,'head', [round(v,3) for v in (o.matrix_world@pb.head)],'matrix_basis',[[round(v,3) for v in r] for r in pb.matrix_basis])
slices('DANI BODY torso slices (|x|<0.35)',evalverts(bpy.data.objects['dani_vega_body']))
# Dani arm cross: distance from arm axis
load('alexa_attire.glb')
arm=[o for o in bpy.context.scene.objects if o.type=='ARMATURE'][0]
for bn in ['J_Hips','J_Shoulder_L','J_Shoulder_R','J_Elbow_L','J_Elbow_R','J_Leg_L','J_Leg_R','J_Head']:
    if bn in arm.pose.bones:
        pb=arm.pose.bones[bn]; b=arm.data.bones[bn]
        print('ALEXA POSE',bn,'posehead',[round(v,3) for v in (arm.matrix_world@pb.head)],'resthead',[round(v,3) for v in (arm.matrix_world@b.head_local)],'resttail',[round(v,3) for v in (arm.matrix_world@b.tail_local)],'basis',[[round(v,3) for v in r] for r in pb.matrix_basis],'bonematrix_local',[[round(v,3) for v in r] for r in b.matrix_local])
for nm in ['M_Body','M_Jacket','M_Brassiere','M_Bottoms','M_Tights','M_Hair','M_Head']:
    slices('ALEXA '+nm,evalverts(bpy.data.objects[nm]))
for m in bpy.data.materials:
    if m.use_nodes:
        bs=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
        if bs: print('MATCOL',m.name,[round(v,3) for v in bs[0].inputs['Base Color'].default_value],'alpha',round(bs[0].inputs['Alpha'].default_value,3),'rough',round(bs[0].inputs['Roughness'].default_value,3))
load('bianca_attire.glb')
arm=[o for o in bpy.context.scene.objects if o.type=='ARMATURE'][0]
for bn in ['J_Hips','J_Shoulder_L','J_Shoulder_R','J_Elbow_L','J_Head','J_Leg_L']:
    if bn in arm.pose.bones:
        pb=arm.pose.bones[bn]; b=arm.data.bones[bn]
        print('BIANCA POSE',bn,'posehead',[round(v,3) for v in (arm.matrix_world@pb.head)],'resthead',[round(v,3) for v in (arm.matrix_world@b.head_local)],'basis',[[round(v,3) for v in r] for r in pb.matrix_basis])
for nm in ['M_Jacket','M_Brassiere','M_Tights','M_Hair','M_Hair_SC_NoBraids','M_Shoes','M_Pierce']:
    slices('BIANCA '+nm,evalverts(bpy.data.objects[nm]))
for m in bpy.data.materials:
    if m.use_nodes:
        bs=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
        if bs: print('MATCOL',m.name,[round(v,3) for v in bs[0].inputs['Base Color'].default_value],'alpha',round(bs[0].inputs['Alpha'].default_value,3))
