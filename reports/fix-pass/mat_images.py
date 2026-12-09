# mat_images.py — per material: image names used + UVMap node targets.
# Names only; never touches image pixels (packed size reads OOM).
import bpy, json, sys

want = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else None
out = {}
for m in bpy.data.materials:
    if want and m.name not in want:
        continue
    if not m.use_nodes:
        continue
    imgs = []
    uvmaps = []
    for n in m.node_tree.nodes:
        if n.bl_idname == 'ShaderNodeTexImage' and n.image:
            imgs.append(n.image.name)
        if n.bl_idname == 'ShaderNodeUVMap':
            uvmaps.append(n.uv_map)
    out[m.name] = {'images': imgs, 'uvmaps': uvmaps}
print('MATIMAGES' + json.dumps(out) + 'MATIMAGES_END')
