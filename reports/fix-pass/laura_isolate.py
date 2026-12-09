# laura_isolate.py — triangle-drop isolation for Laura's Body mesh.
# Usage: blender -b work_laura.blend --python laura_isolate.py -- <variant>
# Variants: full | nokeys | nogroups | noattrs | nouvs | nokeys_nogroups
# Exports ONLY the Body mesh (no skins, no images) to /tmp/laura_<variant>.glb
# and prints the source triangle count. The GLB tri count is read back by the
# caller. Nothing is saved to the source blend.
import bpy, sys, json

variant = sys.argv[sys.argv.index('--') + 1]

body = None
for ob in bpy.data.objects:
    if ob.type == 'MESH' and any(m and m.name == 'Body' for m in ob.data.materials):
        body = ob
        break
if body is None:
    for ob in bpy.data.objects:
        if ob.type == 'MESH' and ob.name == 'Body':
            body = ob
            break
print('ISO body object:', body.name if body else None)
me = body.data
me.calc_loop_triangles()
print('ISO source tris:', len(me.loop_triangles), 'verts:', len(me.vertices),
      'keys:', len(me.shape_keys.key_blocks) - 1 if me.shape_keys else 0,
      'vgroups:', len(body.vertex_groups),
      'uv_layers:', [u.name for u in me.uv_layers],
      'attrs:', [(a.name, a.data_type, a.domain) for a in me.attributes],
      'color_attrs:', [c.name for c in me.color_attributes])

if variant == 'nokeys' or variant == 'nokeys_nogroups':
    if me.shape_keys:
        body.shape_key_clear()
    print('ISO keys cleared')
if variant == 'nogroups' or variant == 'nokeys_nogroups':
    body.vertex_groups.clear()
    print('ISO vgroups cleared')
if variant == 'noattrs':
    for a in list(me.attributes):
        if a.name in ('position',):
            continue
        try:
            me.attributes.remove(a)
        except Exception as e:
            print('ISO attr remove failed', a.name, e)
    for c in list(me.color_attributes):
        try:
            me.color_attributes.remove(c)
        except Exception as e:
            print('ISO color remove failed', c.name, e)
    print('ISO attrs stripped; left:', [a.name for a in me.attributes])
if variant == 'nouvs':
    for u in list(me.uv_layers):
        if u.name != 'UVMap':
            me.uv_layers.remove(u)
    print('ISO uv layers left:', [u.name for u in me.uv_layers])

for o in bpy.data.objects:
    try:
        o.select_set(False)
    except Exception:
        pass
body.hide_viewport = False
body.hide_render = False
try:
    bpy.context.scene.collection.objects.link(body)
except Exception:
    pass
body.select_set(True)
bpy.context.view_layer.objects.active = body
out = f'/tmp/laura_{variant}.glb'
res = bpy.ops.export_scene.gltf(filepath=out, export_format='GLB',
                                use_selection=True, export_apply=False,
                                export_morph=(variant not in ('nokeys', 'nokeys_nogroups')),
                                export_skins=False, export_image_format='NONE',
                                export_animations=False)
print('ISO EXPORT', variant, res, out)
