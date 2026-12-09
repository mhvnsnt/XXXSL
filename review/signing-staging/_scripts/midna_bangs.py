import bpy
o=bpy.data.objects.get("Midna-hair-bangs-low")
print("in_view_layer", o.name in bpy.context.view_layer.objects)
print("cols", [c.name for c in o.users_collection], "parent", o.parent.name if o.parent else None, "hide", o.hide_viewport, o.hide_render, "hide_get", o.hide_get())
def walk(lc,depth=0):
    print(" "*depth, lc.name, "exclude", lc.exclude, "hide_viewport", lc.hide_viewport)
    for ch in lc.children: walk(ch,depth+1)
walk(bpy.context.view_layer.layer_collection)
