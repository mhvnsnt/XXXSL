import bpy, json, sys

argv = sys.argv[sys.argv.index('--')+1:]
blend_path, out_json = argv[0], argv[1]

# factory reset so nothing evaluates
bpy.ops.wm.read_homefile(use_empty=True)

with bpy.data.libraries.load(blend_path, link=False) as (src, dst):
    for attr in ('objects', 'meshes', 'armatures', 'materials', 'images', 'actions', 'collections'):
        try:
            setattr(dst, attr, list(getattr(src, attr)))
        except Exception as e:
            print('skip', attr, e)

data = {}
data['objects_total'] = len(bpy.data.objects)
objs = []
for o in bpy.data.objects:
    e = {'name': o.name, 'type': o.type}
    if o.type == 'MESH':
        e['verts'] = len(o.data.vertices)
        e['polys'] = len(o.data.polygons)
        e['materials'] = [m.name if m else None for m in o.data.materials]
        e['modifiers'] = [{'name': m.name, 'type': m.type} for m in o.modifiers]
        e['particles'] = len(o.particle_systems)
        if o.data.shape_keys:
            kb = o.data.shape_keys.key_blocks
            e['shape_keys'] = {'count': len(kb), 'names': [k.name for k in kb]}
        else:
            e['shape_keys'] = {'count': 0, 'names': []}
        e['vgroups'] = len(o.vertex_groups)
        cons = []
        for c in getattr(o, 'constraints', []):
            cons.append(c.type)
        e['constraints'] = cons
    if o.type == 'ARMATURE':
        bones = o.data.bones
        e['bone_count'] = len(bones)
        e['bone_names'] = [b.name for b in bones]
    objs.append(e)
data['objects'] = objs
# pose bone constraints (physics hints: bone dynamics etc.) — only available if pose exists
pb = {}
for o in bpy.data.objects:
    if o.type == 'ARMATURE' and o.pose:
        lst = []
        for b in o.pose.bones:
            for c in b.constraints:
                lst.append({'bone': b.name, 'constraint': c.name, 'type': c.type})
        if lst:
            pb[o.name] = lst
data['pose_constraints'] = pb
imgs = []
for im in bpy.data.images:
    imgs.append({'name': im.name, 'packed': im.packed_file is not None,
                 'filepath': im.filepath, 'size': list(im.size), 'source': im.source})
data['images'] = imgs
data['materials_total'] = len(bpy.data.materials)
data['actions'] = [{'name': a.name, 'frame_range': list(a.frame_range)} for a in bpy.data.actions]
data['collections'] = [c.name for c in bpy.data.collections]
hints = {}
for o in bpy.data.objects:
    props = {}
    try:
        for k in o.keys():
            if k != '_RNA_UI':
                v = o[k]
                if isinstance(v, (str, int, float)):
                    props[k] = v
    except Exception:
        pass
    if props:
        hints[o.name] = props
data['object_custom_props'] = hints
with open(out_json, 'w') as f:
    json.dump(data, f, indent=1, default=str)
print('LIBINSPECT OK', out_json)
