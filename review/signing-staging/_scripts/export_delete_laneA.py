import bpy, json, sys
argv=sys.argv[sys.argv.index("--")+1:]
keep=set(json.load(open(argv[0]))); outpath=argv[1]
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
props=bpy.ops.export_scene.gltf.get_rna_type().properties
kw=dict(filepath=outpath, export_format='GLB', export_apply=False, export_morph=True, export_skins=True)
if 'export_animations' in props: kw['export_animations']=False
if 'export_animation_mode' in props: kw['export_animation_mode']='ACTIONS'
if 'export_image_format' in props: kw['export_image_format']='AUTO'
if 'export_morph_normal' in props: kw['export_morph_normal']=False
if 'export_morph_tangent' in props: kw['export_morph_tangent']=False
print("EXPORT_RESULT", bpy.ops.export_scene.gltf(**kw), outpath)
