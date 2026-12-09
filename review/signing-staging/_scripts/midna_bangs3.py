import bpy
o=bpy.data.objects.get("Midna-hair-bangs-low")
dg=bpy.context.evaluated_depsgraph_get()
ev=o.evaluated_get(dg)
print("evaluated type", ev.type, "verts", len(ev.data.vertices) if ev.type=='MESH' else None, "polys", len(ev.data.polygons) if ev.type=='MESH' else None)
print("instance_type", o.instance_type, "is_instancer", o.is_instancer, "show_instancer_for_render", o.show_instancer_for_render, "show_instancer_for_viewport", o.show_instancer_for_viewport)
print("display_type", o.display_type, "color", list(o.color))
print("in viewlayer objects visible:", o.name in bpy.context.view_layer.objects)
vl=bpy.context.view_layer
print("object bases state:", [(b.object.name, b.visible_get() if hasattr(b,'visible_get') else '?') for b in [vl.objects.get('Midna-hair-bangs-low')]] if vl.objects.get('Midna-hair-bangs-low') else 'no base')
