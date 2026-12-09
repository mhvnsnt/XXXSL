import bpy, sys, json

argv = sys.argv[sys.argv.index("--") + 1:]
out_path = argv[0]

data = {
    "blender_version": bpy.app.version_string,
    "file_version": list(bpy.data.version),
    "filepath": bpy.data.filepath,
    "objects": [],
    "collections": [],
    "materials_all": sorted([m.name for m in bpy.data.materials]),
    "armatures": [],
}
for col in bpy.data.collections:
    data["collections"].append({"name": col.name, "objects": [o.name for o in col.objects],
                                "children": [c.name for c in col.children], "hide_render": col.hide_render})
for ob in bpy.data.objects:
    entry = {"name": ob.name, "type": ob.type,
             "collections": [c.name for c in ob.users_collection],
             "hide_render": ob.hide_render, "hide_viewport": ob.hide_viewport,
             "visible": ob.visible_get()}
    if ob.type == 'MESH':
        me = ob.data
        entry["verts"] = len(me.vertices)
        entry["polys"] = len(me.polygons)
        entry["materials"] = [ms.material.name if ms.material else None for ms in me.material_slots] if hasattr(me, 'material_slots') else [m.name if m else None for m in me.materials]
        if me.shape_keys:
            entry["shape_keys"] = [kb.name for kb in me.shape_keys.key_blocks]
        else:
            entry["shape_keys"] = []
        entry["vertex_groups"] = [vg.name for vg in ob.vertex_groups]
        entry["modifiers"] = [(m.type, getattr(m, 'object', None).name if getattr(m, 'object', None) else None) for m in ob.modifiers]
    if ob.type == 'ARMATURE':
        entry["bones"] = len(ob.data.bones)
        data["armatures"].append({"name": ob.name, "bones": len(ob.data.bones)})
    data["objects"].append(entry)

with open(out_path, "w") as f:
    json.dump(data, f, indent=1)
print("INVENTORY DONE", out_path)
