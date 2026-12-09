import bpy, sys
from collections import Counter
argv = sys.argv[sys.argv.index('--') + 1:]
target = argv[0]
for ob in bpy.data.objects:
    if ob.type != 'MESH':
        continue
    mats = [ms.material.name if ms.material else 'NONE' for ms in ob.material_slots]
    if ob.name != target and target != '*':
        continue
    cnt = Counter(p.material_index for p in ob.data.polygons)
    print('OBJ', ob.name, 'verts', len(ob.data.vertices), 'polys', len(ob.data.polygons))
    for i, mn in enumerate(mats):
        print('  slot', i, mn, 'faces', cnt.get(i, 0))
    xs = [v.co.x for v in ob.data.vertices]
    print('  xspan', round(min(xs), 3), round(max(xs), 3))
