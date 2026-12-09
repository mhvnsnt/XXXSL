import bpy, json

arm = bpy.data.objects["Lucia"]
cons = {}
for pb in arm.pose.bones:
    if pb.constraints:
        cons[pb.name] = [(c.type, getattr(c, 'subtarget', '')) for c in pb.constraints]
print("CONSTRAINTS:", json.dumps(cons, indent=1)[:3000])
print("DRIVERS on armature:", len(arm.animation_data.drivers) if arm.animation_data and arm.animation_data.drivers else 0)
print("DRIVERS on arm data:", len(arm.data.animation_data.drivers) if arm.data.animation_data and arm.data.animation_data.drivers else 0)
body = bpy.data.objects[" Mesh"]
vgs = [g.name for g in body.vertex_groups]
print("BODY VERTEX GROUPS (%d):" % len(vgs))
print(json.dumps(vgs, indent=0))
hair = bpy.data.objects[" Hair Mesh"]
print("HAIR VERTEX GROUPS:", json.dumps([g.name for g in hair.vertex_groups]))
# finger / face bone names on the rig
bones = [b.name for b in arm.data.bones]
import re
fing = [b for b in bones if re.search(r'(f_|thumb|pinky|index|middle|ring)', b)]
print("FINGER-ISH BONES:", json.dumps(fing))
face = [b for b in bones if re.search(r'(eye|lid|brow|jaw|tongue|teeth|lip)', b, re.I)]
print("FACE BONES:", json.dumps(face))
# material slots + material node summary for body
for i, ms in enumerate(body.material_slots):
    m = ms.material
    if not m:
        print("slot", i, "NONE"); continue
    imgs = []
    if m.use_nodes:
        for n in m.node_tree.nodes:
            if n.type == 'TEX_IMAGE' and n.image:
                imgs.append(n.image.name)
    print("slot", i, m.name, "images:", imgs)
# eyelash / hair materials
for oname in (" Eyelashes", "Genesis 8 Female Eyelashes", " Hair Mesh"):
    o = bpy.data.objects.get(oname)
    if o:
        print(oname, "materials:", [ms.material.name if ms.material else None for ms in o.material_slots])
