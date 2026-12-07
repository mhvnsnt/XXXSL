import bpy, json, sys
print("BLENDER_VERSION", ".".join(str(x) for x in bpy.app.version))
print("EXPORT_MORPH_DEFAULT", bpy.ops.export_scene.gltf.get_rna_type().properties['export_morph'].default)
print("EXPORT_MORPH_NORMAL_DEFAULT", bpy.ops.export_scene.gltf.get_rna_type().properties['export_morph_normal'].default)
print("EXPORT_SKINS_DEFAULT", bpy.ops.export_scene.gltf.get_rna_type().properties['export_skins'].default)
report = {"meshes": [], "armatures": []}
for ob in bpy.data.objects:
    if ob.type == 'MESH':
        me = ob.data
        sk = me.shape_keys
        keys = [kb.name for kb in sk.key_blocks] if sk else []
        # skin weight coverage: verts with any deform group weight > 0
        vg_names = [g.name for g in ob.vertex_groups]
        unweighted = 0
        # group weight lookup per vert
        for v in me.vertices:
            tot = 0.0
            for g in v.groups:
                tot += g.weight
            if tot == 0.0:
                unweighted += 1
        report["meshes"].append({
            "name": ob.name, "verts": len(me.vertices), "polys": len(me.polygons),
            "shape_keys_total": len(keys), "shape_keys_non_basis": max(0, len(keys)-1) if keys else 0,
            "shape_key_names": keys,
            "vertex_groups": len(vg_names), "unweighted_verts": unweighted,
            "modifiers": [(m.type, m.name) for m in ob.modifiers],
            "materials": [m.name if m else None for m in me.materials],
        })
    elif ob.type == 'ARMATURE':
        report["armatures"].append({"name": ob.name, "bones": len(ob.data.bones)})
print("REPORT_JSON_BEGIN")
print(json.dumps(report, indent=1))
print("REPORT_JSON_END")
