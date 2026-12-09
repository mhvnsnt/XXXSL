import bpy, sys
argv=sys.argv[sys.argv.index("--")+1:]
outpath=argv[0]
props=bpy.ops.export_scene.gltf.get_rna_type().properties
kw=dict(filepath=outpath, export_format='GLB', export_apply=False, export_morph=True, export_skins=True)
if 'export_animations' in props: kw['export_animations']=False
if 'export_animation_mode' in props: kw['export_animation_mode']='ACTIONS'
if 'export_image_format' in props: kw['export_image_format']='AUTO'
if 'export_morph_normal' in props: kw['export_morph_normal']=False
if 'export_morph_tangent' in props: kw['export_morph_tangent']=False
print("EXPORT_RESULT", bpy.ops.export_scene.gltf(**kw), outpath)
