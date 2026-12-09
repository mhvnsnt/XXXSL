import bpy, json, sys

out = {"objects": [], "armatures": {}, "materials": {}}
for o in bpy.data.objects:
    info = {"name": o.name, "type": o.type,
            "parent": o.parent.name if o.parent else None,
            "hide_render": o.hide_render, "hide_viewport": o.hide_viewport}
    if o.type == 'MESH':
        info["verts"] = len(o.data.vertices)
        info["polys"] = len(o.data.polygons)
        info["materials"] = [ms.material.name if ms.material else None for ms in o.material_slots]
        info["shape_keys"] = [kb.name for kb in o.data.shape_keys.key_blocks] if o.data.shape_keys else []
        info["modifiers"] = [(m.type, getattr(m, 'object', None).name if getattr(m, 'object', None) else None) for m in o.modifiers]
    out["objects"].append(info)
for o in bpy.data.objects:
    if o.type == 'ARMATURE':
        out["armatures"][o.name] = {
            "bones": [b.name for b in o.data.bones],
            "parents": {b.name: (b.parent.name if b.parent else None) for b in o.data.bones},
            "lengths": {b.name: round(b.length, 4) for b in o.data.bones},
        }
for m in bpy.data.materials:
    nodes = []
    if m.use_nodes:
        for n in m.node_tree.nodes:
            if n.type == 'TEX_IMAGE':
                nodes.append({"image": n.image.name if n.image else None,
                              "packed": bool(n.image and n.image.packed_file)})
    out["materials"][m.name] = {"images": nodes,
                                "surface_render_method": getattr(m, 'surface_render_method', '?'),
                                "use_transparency_overlap": getattr(m, 'use_transparency_overlap', '?')}
print(json.dumps(out, indent=1))
