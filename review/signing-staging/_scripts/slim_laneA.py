import bpy, json, sys
argv=sys.argv[sys.argv.index("--")+1:]
keep=set(json.load(open(argv[0]))); outblend=argv[1]
used=set()
for k in keep:
    ob=bpy.data.objects.get(k)
    if ob and ob.type=='MESH':
        for ms in ob.data.materials:
            if ms and ms.use_nodes:
                for n in ms.node_tree.nodes:
                    if n.type=='TEX_IMAGE' and n.image: used.add(n.image.name)
print("KEEP_MATERIAL_IMAGES", len(used), sorted(used))
print("EXPORT_MISSING_KEEP", [k for k in keep if k not in bpy.data.objects])
for o in list(bpy.data.objects):
    if o.type!='ARMATURE' and o.name not in keep:
        bpy.data.objects.remove(o, do_unlink=True)
for o in bpy.data.objects:
    o.hide_viewport=False; o.hide_render=False
    if o.type=='MESH' and o.data.shape_keys:
        for kb in o.data.shape_keys.key_blocks: kb.mute=False
for _ in range(3):
    try: bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
    except Exception as e: print("PURGE_FAIL", e); break
print("REMAINING", sorted(o.name for o in bpy.data.objects))
bpy.ops.wm.save_as_mainfile(filepath=outblend, compress=False)
print("SLIM_SAVED", outblend)
