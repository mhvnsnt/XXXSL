import bpy, json, sys
argv=sys.argv[sys.argv.index("--")+1:]
keep=set(json.load(open(argv[0]))); outpath=argv[1]
def unexclude(lc):
    lc.exclude=False
    for ch in lc.children: unexclude(ch)
unexclude(bpy.context.view_layer.layer_collection)
for c in bpy.data.collections:
    c.hide_viewport=False; c.hide_render=False
# pass 1: unhide kept meshes + unmute their shape keys (source-mute is a UI state, not geometry loss)
for o in bpy.data.objects:
    if o.name in keep:
        o.hide_viewport=False; o.hide_render=False
        if o.type=='MESH' and o.data.shape_keys:
            for kb in o.data.shape_keys.key_blocks: kb.mute=False
bpy.context.view_layer.update()
# pass 2: select armatures + kept objects; link in armatures missing from view layer
bpy.ops.object.select_all(action='DESELECT')
missing=[]
for o in bpy.data.objects:
    if o.type=='ARMATURE' or o.name in keep:
        try: o.select_set(True)
        except Exception as e:
            if o.type=='ARMATURE':
                try:
                    bpy.context.scene.collection.objects.link(o); o.select_set(True); print('LINKED_IN', o.name)
                except Exception as e2: print('ARMATURE_NOT_IN_VIEWLAYER', o.name, e2)
            else: print('SELECT_FAIL', o.name, e)
for k in keep:
    if k not in bpy.data.objects: missing.append(k)
    elif not bpy.data.objects[k].select_get(): print('NOT_SELECTED', k)
used=set()
for k in keep:
    ob=bpy.data.objects.get(k)
    if ob and ob.type=='MESH':
        for ms in ob.data.materials:
            if ms and ms.use_nodes:
                for n in ms.node_tree.nodes:
                    if n.type=='TEX_IMAGE' and n.image: used.add(n.image.name)
print("KEEP_MATERIAL_IMAGES", len(used), sorted(used))
print("EXPORT_MISSING_KEEP", missing)
props=bpy.ops.export_scene.gltf.get_rna_type().properties
kw=dict(filepath=outpath, export_format='GLB', use_selection=True, export_apply=False, export_morph=True, export_skins=True)
if 'export_animations' in props: kw['export_animations']=False
if 'export_animation_mode' in props: kw['export_animation_mode']='ACTIONS'
if 'export_image_format' in props: kw['export_image_format']='AUTO'
print("EXPORT_RESULT", bpy.ops.export_scene.gltf(**kw), outpath)
