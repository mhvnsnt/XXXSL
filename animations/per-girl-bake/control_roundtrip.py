import bpy, sys
argv = sys.argv[sys.argv.index("--") + 1:]
src, out = argv[0], argv[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', use_selection=True,
                          export_morph=True, export_morph_normal=True,
                          export_skins=True, export_apply=False,
                          export_extras=True, export_yup=True)
print("CONTROL EXPORT DONE")
