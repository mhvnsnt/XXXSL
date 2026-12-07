import bpy, sys, os
argv = sys.argv[sys.argv.index("--")+1:]
out_off, out_on = argv[0], argv[1]
for ob in bpy.data.objects:
    ob.select_set(False)
for ob in bpy.data.objects:
    if ob.type == 'MESH' and ob.name.startswith('MileenaX'):
        ob.select_set(True)
    if ob.type == 'ARMATURE' and ob.name == 'Mileena_Rig':
        ob.select_set(True)
sel = sorted(o.name for o in bpy.context.selected_objects)
print("SELECTED", len(sel), sel)
bpy.context.view_layer.objects.active = bpy.data.objects['Mileena_Rig']
base = dict(filepath="", export_format='GLB', use_selection=True,
            export_animations=False, export_skins=True, export_yup=True,
            export_def_bones=True, export_apply=False,
            export_lights=False, export_cameras=False,
            export_image_format='AUTO')
kw = dict(base); kw.update(filepath=out_off, export_morph=False, export_morph_normal=False)
bpy.ops.export_scene.gltf(**kw)
print("EXPORTED_OFF", out_off, os.path.getsize(out_off))
kw = dict(base); kw.update(filepath=out_on, export_morph=True, export_morph_normal=True)
bpy.ops.export_scene.gltf(**kw)
print("EXPORTED_ON", out_on, os.path.getsize(out_on))
