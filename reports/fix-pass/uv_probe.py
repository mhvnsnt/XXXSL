# uv_probe.py <mesh_name>: per material-slot, per UV-layer UV bbox of the faces
# using that material. Identifies which layer carries tile-layout UVs per zone.
import bpy, sys
mesh_name = sys.argv[sys.argv.index('--') + 1]
ob = bpy.data.objects[mesh_name]
me = ob.data
layers = [l.name for l in me.uv_layers]
print('LAYERS', layers)
slot_names = [(ms.material.name if ms.material else None) for ms in ob.material_slots]
from collections import defaultdict
bbox = {}
for poly in me.polygons:
    mi = poly.material_index
    for li, lname in enumerate(layers):
        data = me.uv_layers[li].data
        us = [data[i].uv.x for i in poly.loop_indices]
        vs = [data[i].uv.y for i in poly.loop_indices]
        key = (mi, lname)
        if key not in bbox:
            bbox[key] = [min(us), max(us), min(vs), max(vs), 0]
        b = bbox[key]
        b[0] = min(b[0], min(us)); b[1] = max(b[1], max(us))
        b[2] = min(b[2], min(vs)); b[3] = max(b[3], max(vs)); b[4] += 1
for (mi, lname), b in sorted(bbox.items()):
    print(f"MAT {slot_names[mi]} LAYER {lname} u[{b[0]:.2f},{b[1]:.2f}] v[{b[2]:.2f},{b[3]:.2f}] faces={b[4]}")
# also: which UV layer does each material's diffuse tex node use?
for mat in bpy.data.materials:
    if not mat.use_nodes: continue
    for n in mat.node_tree.nodes:
        if n.type == 'UVMAP':
            print('UVMAPNODE', mat.name, '->', n.uv_map)
