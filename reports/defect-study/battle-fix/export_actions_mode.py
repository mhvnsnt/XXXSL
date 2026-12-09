"""Export ONE clip from baked_scene.blend via ACTIONS mode (the
pilot's 4.2.9 route) to test whether its channel sampling is correct
where NLA_TRACKS mode garbles disconnected-bone translations.
Usage: blender -b baked_scene.blend --python export_actions_mode.py -- <clip> <out>"""
import bpy, sys

argv = sys.argv[sys.argv.index('--') + 1:]
clip, out = argv[0], argv[1]
TGT = bpy.data.objects["Lucia"]
for track in list(TGT.animation_data.nla_tracks):
    TGT.animation_data.nla_tracks.remove(track)
TGT.animation_data.action = bpy.data.actions[clip]
bpy.context.scene.frame_set(bpy.context.scene.frame_start)
bpy.ops.object.select_all(action='DESELECT')
for name in (" Mesh", " Eyelashes", "Genesis 8 Female Eyelashes",
             " Hair Mesh", "Lucia", "Hair_Rig"):
    bpy.data.objects[name].select_set(True)
bpy.context.view_layer.objects.active = TGT
bpy.ops.export_scene.gltf(
    filepath=out, export_format='GLB', use_selection=True,
    export_morph=True, export_morph_normal=True, export_skins=True,
    export_animations=True, export_animation_mode='ACTIONS',
    export_optimize_animation_size=False,
    export_apply=False, export_extras=True, export_yup=True,
)
print("ACTIONS EXPORT DONE", clip, out)
