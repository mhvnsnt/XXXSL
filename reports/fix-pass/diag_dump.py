# Read-only blend dump: objects, bones, shape keys, material Principled wiring, images.
import bpy, json

out = {"objects": [], "materials": {}, "images": []}
for ob in bpy.data.objects:
    e = {"name": ob.name, "type": ob.type}
    if ob.type == 'ARMATURE':
        e["bones"] = len(ob.data.bones)
    if ob.type == 'MESH':
        e["verts"] = len(ob.data.vertices)
        e["polys"] = len(ob.data.polygons)
        if ob.data.shape_keys:
            e["keys"] = [kb.name for kb in ob.data.shape_keys.key_blocks[1:]]
        e["mats"] = [ms.material.name if ms.material else None for ms in ob.material_slots]
        e["uvs"] = [l.name for l in ob.data.uv_layers]
    out["objects"].append(e)

for mat in bpy.data.materials:
    m = {"use_nodes": mat.use_nodes}
    if mat.use_nodes:
        for n in mat.node_tree.nodes:
            if n.type == 'BSDF_PRINCIPLED':
                def sock(name):
                    s = n.inputs.get(name)
                    if s is None: return None
                    if s.links:
                        ln = s.links[0].from_node
                        if ln.type == 'TEX_IMAGE':
                            return {"tex": ln.image.name if ln.image else None}
                        return {"node": ln.type}
                    try:
                        v = s.default_value
                        return {"val": [round(float(x), 4) for x in v]} if hasattr(v, '__len__') else {"val": float(v)}
                    except Exception:
                        return None
                m["base"] = sock('Base Color')
                m["rough"] = sock('Roughness')
                m["metal"] = sock('Metallic')
                m["emis"] = sock('Emission Color') or sock('Emission')
                m["emis_str"] = sock('Emission Strength')
                m["alpha"] = sock('Alpha')
                m["normal_node"] = any(x.type == 'NORMAL_MAP' for x in mat.node_tree.nodes)
    out["materials"][mat.name] = m

for im in bpy.data.images:
    out["images"].append({"name": im.name, "path": im.filepath, "size": list(im.size), "packed": bool(im.packed_file)})

print("DIAGDUMP_BEGIN")
print(json.dumps(out, indent=1))
print("DIAGDUMP_END")
