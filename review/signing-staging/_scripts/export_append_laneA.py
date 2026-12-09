import bpy, json, sys
argv=sys.argv[sys.argv.index("--")+1:]
src=argv[0]; keep=set(json.load(open(argv[1]))); armatures=set(json.load(open(argv[2]))); outpath=argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True)
want=sorted(keep|armatures)
with bpy.data.libraries.load(src, link=False) as (df, dt):
    avail=set(df.objects)
    dt.objects=[n for n in want if n in avail]
    print("APPEND_MISSING", [n for n in want if n not in avail])
for o in dt.objects:
    if o is None: continue
    try: bpy.context.scene.collection.objects.link(o)
    except Exception as e: print("LINK_FAIL", o.name, e)
    o.hide_viewport=False; o.hide_render=False
    if o.type=='MESH' and o.data.shape_keys:
        for kb in o.data.shape_keys.key_blocks: kb.mute=False
used=set()
for k in keep:
    ob=bpy.data.objects.get(k)
    if ob and ob.type=='MESH':
        for ms in ob.data.materials:
            if ms and ms.use_nodes:
                for n in ms.node_tree.nodes:
                    if n.type=='TEX_IMAGE' and n.image: used.add(n.image.name)
print("KEEP_MATERIAL_IMAGES", len(used), sorted(used))
print("SCENE_OBJECTS", sorted(o.name for o in bpy.data.objects))
props=bpy.ops.export_scene.gltf.get_rna_type().properties
kw=dict(filepath=outpath, export_format='GLB', export_apply=False, export_morph=True, export_skins=True)
if 'export_animations' in props: kw['export_animations']=False
if 'export_animation_mode' in props: kw['export_animation_mode']='ACTIONS'
if 'export_image_format' in props: kw['export_image_format']='AUTO'
if 'export_morph_normal' in props: kw['export_morph_normal']=False
if 'export_morph_tangent' in props: kw['export_morph_tangent']=False
print("EXPORT_RESULT", bpy.ops.export_scene.gltf(**kw), outpath)
