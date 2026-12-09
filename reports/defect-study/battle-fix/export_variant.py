"""Export variants from baked_scene.blend to bisect the hair-bind shift.
Usage: blender -b baked_scene.blend --python export_variant.py -- <variant> <out.glb>
Variants: asis | strip_anim | pose_rest | strip_and_reset"""
import bpy, sys
from mathutils import Matrix

argv = sys.argv[sys.argv.index('--') + 1:]
variant, out = argv[0], argv[1]
TGT = bpy.data.objects['Lucia']
HAIR = bpy.data.objects['Hair_Rig']

if variant in ('strip_anim', 'strip_and_reset'):
    ad = TGT.animation_data
    for track in list(ad.nla_tracks):
        ad.nla_tracks.remove(track)
    ad.action = None
    for a in list(bpy.data.actions):
        bpy.data.actions.remove(a)
if variant == 'pose_rest':
    TGT.data.pose_position = 'REST'
    HAIR.data.pose_position = 'REST'
if variant == 'strip_and_reset':
    for arm in (TGT, HAIR):
        for pb in arm.pose.bones:
            pb.matrix_basis = Matrix.Identity(4)

bpy.context.scene.frame_set(bpy.context.scene.frame_start)
bpy.context.view_layer.update()
bpy.ops.object.select_all(action='DESELECT')
for name in (" Mesh", " Eyelashes", "Genesis 8 Female Eyelashes",
             " Hair Mesh", "Lucia", "Hair_Rig"):
    bpy.data.objects[name].select_set(True)
bpy.context.view_layer.objects.active = TGT
bpy.ops.export_scene.gltf(
    filepath=out, export_format='GLB', use_selection=True,
    export_morph=True, export_morph_normal=True, export_skins=True,
    export_animations=(variant in ('asis', 'pose_rest')),
    export_animation_mode='NLA_TRACKS',
    export_optimize_animation_size=False,
    export_apply=False, export_extras=True, export_yup=True,
)
print("VARIANT DONE", variant, out)
