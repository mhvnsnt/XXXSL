import bpy, os
from mathutils import Vector
SRC=os.path.expanduser('~/workspace/xxxsl-base-default-law/files')
def load(n):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=os.path.join(SRC,n)); bpy.context.view_layer.update()
def ev(o):
    dg=bpy.context.evaluated_depsgraph_get(); eo=o.evaluated_get(dg); em=eo.to_mesh()
    ws=[eo.matrix_world@v.co for v in em.vertices]; eo.to_mesh_clear(); return ws
def centroid_along(label, ws, a, b):
    a,b=Vector(a),Vector(b); u=(b-a).normalized()
    for t in (0.15,0.3,0.5,0.7,0.85):
        c=a+(b-a)*t
        pts=[p for p in ws if abs((p-a).dot(u)-t*(b-a).length)<0.03]
        if pts:
            cen=sum(pts,Vector())/len(pts)
            rad=max((p-cen).length for p in pts)
            print(label,f"t={t} n={len(pts)} centroid={[round(v,3) for v in cen]} axispt={[round(v,3) for v in c]} offset={[round(v,3) for v in cen-c]} maxrad={rad:.3f}")
load('dani_vega.glb'); body=bpy.data.objects['dani_vega_body']; ws=ev(body)
# Dani L arm flesh: x>0.14, z 1.0-1.5, exclude torso x<0.2&z>1.35 approx via distance to axis
sh,wr=(0.151,0.047,1.447),(0.497,-0.021,1.083)
u=(Vector(wr)-Vector(sh)).normalized()
arm=[p for p in ws if 0.02<(p-Vector(sh)).dot(u)<0.55 and (p-Vector(sh)-u*(p-Vector(sh)).dot(u)).length<0.12]
centroid_along('DANI arm flesh',arm,sh,wr)
load('alexa_attire.glb')
sh2,wr2=(0.170,0.0,1.552),(0.697,-0.098,1.412)
u2=(Vector(wr2)-Vector(sh2)).normalized()
for nm in ('M_Body','M_Jacket'):
    ws=ev(bpy.data.objects[nm])
    arm=[p for p in ws if 0.02<(p-Vector(sh2)).dot(u2)<0.58 and (p-Vector(sh2)-u2*(p-Vector(sh2)).dot(u2)).length<0.14 and p.x>0.15]
    centroid_along('ALEXA '+nm,arm,sh2,wr2)
# jacket sleeve angular coverage at t=0.4: points around axis
ws=ev(bpy.data.objects['M_Jacket'])
pts=[p for p in ws if abs((p-Vector(sh2)).dot(u2)-0.22)<0.03 and p.x>0.15]
print('jacket slice pts',len(pts),'y range',round(min(p.y for p in pts),3),round(max(p.y for p in pts),3),'z',round(min(p.z for p in pts),3),round(max(p.z for p in pts),3))
ws=ev(bpy.data.objects['M_Body'])
pts=[p for p in ws if abs((p-Vector(sh2)).dot(u2)-0.22)<0.03 and p.x>0.15]
print('body slice pts',len(pts),'y range',round(min(p.y for p in pts),3),round(max(p.y for p in pts),3),'z',round(min(p.z for p in pts),3),round(max(p.z for p in pts),3))
import struct,json
for n in ('alexa_attire','bianca_attire'):
    d=open(os.path.join(SRC,n+'.glb'),'rb').read(); ln=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+ln])
    print(n,[(m.get('name'),m.get('alphaMode'),m.get('alphaCutoff')) for m in j['materials']])
