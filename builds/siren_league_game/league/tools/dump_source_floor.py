# dump_source_floor.py — read-only source dump for the SOURCE FLOOR
# registry (SOURCE_FLOOR_RULE.md). Opens the blend, never saves it.
# Usage: blender -b <source.blend> --python dump_source_floor.py -- <out.json>
import bpy
import json
import sys

argv = sys.argv[sys.argv.index('--') + 1:]
OUT = argv[0]

data = {'source_blend': bpy.data.filepath, 'armatures': {}, 'meshes': {},
        'physics': {'cloth_objects': [], 'soft_body_objects': [],
                    'rigid_body_objects': []}}
for ob in bpy.data.objects:
    for m in ob.modifiers:
        if m.type == 'CLOTH':
            data['physics']['cloth_objects'].append(ob.name)
        elif m.type == 'SOFT_BODY':
            data['physics']['soft_body_objects'].append(ob.name)
    if ob.rigid_body:
        data['physics']['rigid_body_objects'].append(ob.name)
    if ob.type == 'ARMATURE':
        data['armatures'][ob.name] = {
            'bones': {b.name: (b.parent.name if b.parent else None)
                      for b in ob.data.bones}}
    elif ob.type == 'MESH':
        keys = []
        if ob.data.shape_keys:
            keys = [kb.name for kb in ob.data.shape_keys.key_blocks[1:]]
        data['meshes'][ob.name] = {'shape_keys': keys,
                                   'verts': len(ob.data.vertices)}
with open(OUT, 'w') as f:
    json.dump(data, f, indent=1)
print('DUMPED', OUT)
