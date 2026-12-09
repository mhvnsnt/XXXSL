import bpy
o=bpy.data.objects.get("Midna-hair-bangs-low")
print("modifiers", [(m.name,m.type,getattr(m,'object',None).name if getattr(m,'object',None) else None) for m in o.modifiers])
print("constraints", [(c.name,c.type) for c in o.constraints])
print("parent_type", o.parent_type, "scale", list(o.scale), "loc", list(o.location))
print("vgrops", len(o.vertex_groups), "mats", [m.name if m else None for m in o.data.materials])
print("selected test")
bpy.ops.object.select_all(action='DESELECT')
o.hide_viewport=False; o.hide_render=False
o.select_set(True)
print("selected", o.select_get())
print("solo export")
print(bpy.ops.export_scene.gltf(filepath="/tmp/bangs_test.glb", export_format='GLB', use_selection=True, export_apply=False))
