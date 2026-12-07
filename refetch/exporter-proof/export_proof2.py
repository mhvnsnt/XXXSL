import bpy, sys, os
argv = sys.argv[sys.argv.index("--")+1:]
out = argv[0]
# THE FIX, step 1: unmute every shape key (value stays as-is; muted keys are
# all at 0.0, so the rest pose does not change). The exporter skips muted keys.
unmuted = 0
for ob in bpy.data.objects:
    if ob.type == 'MESH' and ob.data.shape_keys:
        for kb in ob.data.shape_keys.key_blocks:
            if kb.mute:
                kb.mute = False
                unmuted += 1
print("UNMUTED", unmuted, "shape keys")
for ob in bpy.data.objects:
    ob.select_set(False)
for ob in bpy.data.objects:
    if ob.type == 'MESH' and ob.name.startswith('MileenaX'):
        ob.select_set(True)
    if ob.type == 'ARMATURE' and ob.name == 'Mileena_Rig':
        ob.select_set(True)
print("SELECTED", len(bpy.context.selected_objects))
bpy.context.view_layer.objects.active = bpy.data.objects['Mileena_Rig']
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', use_selection=True,
    export_animations=False, export_skins=True, export_yup=True,
    export_def_bones=True, export_apply=False,
    export_lights=False, export_cameras=False, export_image_format='AUTO',
    export_morph=True, export_morph_normal=True)
print("EXPORTED_FIXED", out, os.path.getsize(out))
# report why 5 meshes were not selected last time: hidden?
for n in ('MileenaX_brows','MileenaX_eyes_cornea','MileenaX_hair2','MileenaX_mypanty','MileenaX_saiBack'):
    ob = bpy.data.objects.get(n)
    if ob:
        print("HIDDEN_CHECK", n, "hide_viewport=", ob.hide_viewport, "hide_render=", ob.hide_render, "hide_get=", ob.hide_get(), "in_collections=", [c.name for c in ob.users_collection])
