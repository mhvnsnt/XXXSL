"""Write the animations-only GLB for one girl from her master-baked GLB.

Usage: python export_anim_only.py -- --in <girl>_baked.glb --out <girl>_anims.glb

Keeps only the body armature (the one with the most bones) and its
actions; meshes, textures and helper rigs are left out, so the file is
small. In the game the clips are applied to her ORIGINAL model (which
keeps every bone, shape key, morph and animation she came with): bone
names are identical because the bake keyed her own rig.
"""
import sys, json, struct, os
import bpy
argv = sys.argv[sys.argv.index("--") + 1:]
IN = argv[argv.index("--in") + 1]
OUT = argv[argv.index("--out") + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=IN)
arms = [o for o in bpy.data.objects if o.type == 'ARMATURE']
body = max(arms, key=lambda o: len(o.data.bones))
names_in = None
d = open(IN, 'rb').read(); (l,) = struct.unpack_from('<I', d, 12)
names_in = sorted(a.get('name') for a in json.loads(d[20:20 + l]).get('animations', []))
for o in list(bpy.data.objects):
    if o is not body and o not in body.children_recursive or o.type != 'ARMATURE':
        if o is not body:
            bpy.data.objects.remove(o, do_unlink=True)
# keep the body's parent chain transform: re-parent clears nothing here,
# the importer puts armatures at the top level
for a in bpy.data.actions:
    a.use_fake_user = True
if body.animation_data:
    body.animation_data.action = None
bpy.ops.object.select_all(action='DESELECT')
body.select_set(True)
bpy.context.view_layer.objects.active = body
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True,
                          export_animations=True, export_animation_mode='ACTIONS',
                          export_skins=True, export_morph=False,
                          export_optimize_animation_size=True, export_yup=True)
d = open(OUT, 'rb').read(); (l,) = struct.unpack_from('<I', d, 12)
names_out = sorted(a.get('name') for a in json.loads(d[20:20 + l]).get('animations', []))
print("ANIM-ONLY", os.path.basename(OUT), os.path.getsize(OUT), "bytes,", len(names_out), "clips")
if [n.split('.')[0] for n in names_out] != [n.split('.')[0] for n in names_in]:
    print("CLIP NAME MISMATCH", names_in, names_out); sys.exit(1)
