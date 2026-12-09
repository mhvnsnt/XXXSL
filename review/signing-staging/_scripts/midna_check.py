import bpy
for name in ["Midna-hair-bangs-low","Midna-Eyebrows","Midna-TinyEye.L","Midna-TinyEye.R","Midna-body"]:
    o=bpy.data.objects.get(name)
    if not o: print(name,"MISSING"); continue
    print(name,"type",o.type,"hide_viewport",o.hide_viewport,"hide_render",o.hide_render)
    if o.type=='MESH':
        print("  verts",len(o.data.vertices),"polys",len(o.data.polygons),"meshdata",o.data.name)
        sk=o.data.shape_keys
        if sk:
            for k in sk.key_blocks: print("   key",k.name,"value",round(k.value,3),"mute",k.mute)
