import bpy
for n in ["Midna-hair-bangs-low","Midna-hair_pin-low","Midna-hair-bangs-Up"]:
    o=bpy.data.objects.get(n)
    if not o: print(n,"MISSING"); continue
    print(n, "| lib:", o.library.filepath if o.library else None, "| override:", bool(o.override_library),
          "| data_lib:", o.data.library.filepath if getattr(o.data,'library',None) else None,
          "| hide_vp:", o.hide_viewport, "| hide_render:", o.hide_render, "| visible_get:", o.visible_get(),
          "| parent:", o.parent.name if o.parent else None, "| cols:", [c.name for c in o.users_collection],
          "| restrictflag via vl:", o.name in bpy.context.view_layer.objects)
