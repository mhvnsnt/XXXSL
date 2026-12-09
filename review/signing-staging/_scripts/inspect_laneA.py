import bpy, json, sys
argv=sys.argv[sys.argv.index("--")+1:]
out=argv[0]
data={"objects":[],"armatures":{},"meshes":{},"images":[],"collections":{}}
for c in bpy.data.collections:
    data["collections"][c.name]=[o.name for o in c.objects]
for o in bpy.data.objects:
    d={"name":o.name,"type":o.type,"parent":o.parent.name if o.parent else None,"cols":[c.name for c in o.users_collection]}
    if o.type=="MESH":
        data["meshes"][o.name]={"verts":len(o.data.vertices),"shape_keys":[k.name for k in o.data.shape_keys.key_blocks] if o.data.shape_keys else [],"materials":[m.name if m else None for m in o.data.materials]}
    if o.type=="ARMATURE":
        data["armatures"][o.name]=len(o.data.bones)
    data["objects"].append(d)
data["images"]=[{"name":i.name,"size":list(i.size),"packed":bool(i.packed_file),"filepath":i.filepath} for i in bpy.data.images]
json.dump(data,open(out,"w"),indent=1)
print("INSPECT_DONE", out)
