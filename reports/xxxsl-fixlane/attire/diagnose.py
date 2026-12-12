import bpy, os, json, math
from mathutils import Vector
BASE=os.path.expanduser('~/workspace/xxxsl-base-default-law/files')
def imp(name):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=os.path.join(BASE,name))
    bpy.context.view_layer.update()
    print(f"\n=== {name} ===")
    for o in bpy.context.scene.objects:
        print(f"OBJ {o.name} type={o.type} parent={o.parent.name if o.parent else '-'} loc={tuple(round(v,4) for v in o.location)} scale={tuple(round(v,4) for v in o.scale)} rot={tuple(round(math.degrees(v),1) for v in o.rotation_euler)} dims={tuple(round(v,4) for v in o.dimensions)}")
        if o.type=='MESH':
            # world bbox from bound_box
            pts=[o.matrix_world @ Vector(c) for c in o.bound_box]
            mn=[min(p[i] for p in pts) for i in range(3)]; mx=[max(p[i] for p in pts) for i in range(3)]
            print(f"  bbox mn={ [round(v,4) for v in mn]} mx={[round(v,4) for v in mx]} verts={len(o.data.vertices)} mats={[m.name if m else None for m in o.data.materials]} vgroups={len(o.vertex_groups)} mods={[(m.type, getattr(m,'object',None).name if getattr(m,'object',None) else '') for m in o.modifiers]}")
            # evaluated bbox (posed)
            dg=bpy.context.evaluated_depsgraph_get(); eo=o.evaluated_get(dg); em=eo.to_mesh()
            if em and len(em.vertices):
                ws=[eo.matrix_world @ v.co for v in em.vertices]
                mn=[min(p[i] for p in ws) for i in range(3)]; mx=[max(p[i] for p in ws) for i in range(3)]
                print(f"  EVAL bbox mn={[round(v,4) for v in mn]} mx={[round(v,4) for v in mx]}")
            eo.to_mesh_clear()
        if o.type=='ARMATURE':
            print(f"  bones={len(o.data.bones)}")
            keys=['hips','pelvis','spine','chest','neck','head','shoulder','clavicle','upper_arm','elbow','forearm','wrist','hand','thigh','shin','foot','toe','ankle','knee','J_Hips','J_Spine','J_Chest','J_Neck','J_Head','J_Clavicle','J_Shoulder','J_Elbow','J_Wrist','J_Hip','J_Knee','J_Ankle','J_Toe']
            for b in o.data.bones:
                if any(k.lower() in b.name.lower() for k in keys) and not any(x in b.name for x in ['twist','bend','ik','fk','pole','parent','link','stub','F0','F1','F2','F3','gaze','rev','inv']):
                    hw=o.matrix_world @ b.head_local; tw=o.matrix_world @ b.tail_local
                    print(f"  BONE {b.name} head={[round(v,4) for v in hw]} tail={[round(v,4) for v in tw]} len={round((tw-hw).length,4)} parent={b.parent.name if b.parent else '-'}")
    print("IMAGES", [(i.name, i.size[:]) for i in bpy.data.images])
    for m in bpy.data.materials:
        if m.use_nodes:
            tex=[n.image.name if n.type=='TEX_IMAGE' and n.image else n.type for n in m.node_tree.nodes]
            print(f"MAT {m.name} nodes={tex} blend={getattr(m,'blend_method','?')} alpha={getattr(m,'surface_render_method','?')}")
for n in ['dani_vega.glb','alexa_attire.glb','bianca_attire.glb']:
    imp(n)
