# names_probe.py — light inventory: object names/types, material slots, UV
# layer names. NEVER touches image pixels (packed-image size reads OOM'd the
# diag dump on the 700MB+ hobossy blends).
import bpy, json

out = {'objects': [], 'materials': [], 'images': []}
for o in bpy.data.objects:
    d = {'name': o.name, 'type': o.type, 'parent': o.parent.name if o.parent else None,
         'hide_v': o.hide_viewport, 'hide_r': o.hide_render}
    if o.type == 'MESH':
        d['verts'] = len(o.data.vertices)
        d['mats'] = [m.name if m else None for m in o.data.materials]
        d['uvs'] = [u.name for u in o.data.uv_layers]
        d['keys'] = len(o.data.shape_keys.key_blocks) - 1 if o.data.shape_keys else 0
    if o.type == 'ARMATURE':
        d['bones'] = len(o.data.bones)
    out['objects'].append(d)
for m in bpy.data.materials:
    out['materials'].append(m.name)
for i in bpy.data.images:
    out['images'].append({'name': i.name, 'packed': bool(i.packed_file)})
print('NAMESPROBE' + json.dumps(out) + 'NAMESPROBE_END')
