# KayKit re-split — XXXSL recovery, Suggestion 4 closure run
# Splits the 4 recovered KayKit Adventurers characters (CC0, KayKit-Game-Assets)
# into the builder's documented piece set:
#   knight helmet x1, tops x4 (Body+ArmLeft+ArmRight), bottoms x4 (LegLeft+LegRight), capes x4
# Uses Blender's official glTF exporter (bpy.ops.export_scene.gltf).
# Run: blender -b --factory-startup -noaudio --python kaykit_split.py
import bpy, os, sys

SRC = os.path.expanduser('~/workspace/xxxsl-recovery/sources/kaykit-character-pack-adventures')
OUT = os.path.expanduser('~/workspace/xxxsl-recovery/sources/kaykit-split')
os.makedirs(OUT, exist_ok=True)

CHARS = {
    'Knight':    'Knight.glb',
    'Barbarian': 'Barbarian.glb',
    'Mage':      'Mage.glb',
    'Rogue':     'Rogue.glb',
}

def pieces_for(char):
    p = [(f'{char}-top',    [f'{char}_Body', f'{char}_ArmLeft', f'{char}_ArmRight']),
         (f'{char}-bottom', [f'{char}_LegLeft', f'{char}_LegRight']),
         (f'{char}-cape',   [f'{char}_Cape'])]
    if char == 'Knight':
        p.append(('knight-helmet', ['Knight_Helmet']))
    return [(name.lower(), keep) for name, keep in p]

def export_piece(src_path, keep_names, out_path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=src_path)
    keep = set(keep_names)
    missing = keep - {o.name for o in bpy.data.objects}
    if missing:
        print(f'SKIP {out_path}: objects not found in {src_path}: {missing}')
        return False
    for obj in list(bpy.data.objects):
        if obj.type == 'MESH' and obj.name not in keep:
            bpy.data.objects.remove(obj, do_unlink=True)
    bpy.ops.export_scene.gltf(filepath=out_path, export_format='GLB',
                              export_animations=False, export_apply=False)
    print(f'EXPORTED {out_path} keep={sorted(keep)}')
    return True

results = []
for char, fname in CHARS.items():
    src = os.path.join(SRC, fname)
    for piece_name, keep in pieces_for(char):
        out = os.path.join(OUT, piece_name + '.glb')
        results.append((piece_name, export_piece(src, keep, out)))

print('SUMMARY:', results)
if not all(ok for _, ok in results):
    sys.exit(1)
