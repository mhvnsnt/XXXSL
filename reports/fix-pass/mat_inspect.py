# Dump material node wiring for kept meshes: what feeds Principled Base Color,
# which other BSDFs exist, UV layers per mesh, image filepaths.
# Usage: blender -b <blend> --python mat_inspect.py -- [objname ...]  (no args = all meshes with skin-ish names)
import bpy, sys, json

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
want = set(argv)

def src_desc(node, sock, depth=0):
    """Describe what's linked into a socket, following one hop through mix/reroute/value nodes."""
    if not sock.links:
        if hasattr(sock, 'default_value'):
            try:
                return {'const': [round(float(x), 4) for x in sock.default_value]} if hasattr(sock.default_value, '__len__') else {'const': sock.default_value}
            except Exception:
                return {'const': str(sock.default_value)}
        return {'const': None}
    l = sock.links[0]
    n = l.from_node
    out = {'node': n.type, 'name': n.name, 'from_socket': l.from_socket.name}
    if n.type == 'TEX_IMAGE':
        out['image'] = n.image.name if n.image else None
        out['colorspace'] = n.image.colorspace_settings.name if n.image else None
        # find UV input
        uv = n.inputs.get('Vector')
        if uv and uv.links:
            un = uv.links[0].from_node
            out['uv_src'] = {'node': un.type, 'name': un.name}
            if un.type == 'UVMAP':
                out['uv_src']['uv_map'] = un.uv_map
    if n.type in ('MIX', 'MIX_RGB') and depth < 3:
        out['A'] = src_desc(n, n.inputs[6], depth + 1) if len(n.inputs) > 6 else None
        out['B'] = src_desc(n, n.inputs[7], depth + 1) if len(n.inputs) > 7 else None
    if n.type == 'GROUP' and depth < 2:
        out['group'] = n.node_tree.name if n.node_tree else None
    return out

report = {}
for ob in bpy.data.objects:
    if ob.type != 'MESH':
        continue
    if want and ob.name not in want:
        continue
    entry = {'uv_layers': [uv.name for uv in ob.data.uv_layers],
             'active_uv': ob.data.uv_layers.active.name if ob.data.uv_layers.active else None,
             'materials': []}
    for ms in ob.data.materials:
        if ms is None:
            entry['materials'].append(None)
            continue
        m = {'name': ms.name, 'blend': ms.surface_render_method if hasattr(ms, 'surface_render_method') else getattr(ms, 'blend_method', None)}
        if ms.use_nodes:
            nt = ms.node_tree
            m['nodes'] = [(n.type, n.name) for n in nt.nodes]
            for n in nt.nodes:
                if n.type == 'BSDF_PRINCIPLED':
                    m['principled'] = {
                        'BaseColor': src_desc(n, n.inputs['Base Color']),
                        'Roughness': src_desc(n, n.inputs['Roughness']),
                        'Alpha': src_desc(n, n.inputs['Alpha']),
                        'Normal': src_desc(n, n.inputs['Normal']),
                        'Emission': src_desc(n, n.inputs['Emission Color']) if 'Emission Color' in n.inputs else None,
                    }
                if n.type == 'OUTPUT_MATERIAL':
                    m['surface'] = src_desc(n, n.inputs['Surface'])
        entry['materials'].append(m)
    report[ob.name] = entry

imgs = {}
for im in bpy.data.images:
    imgs[im.name] = {'path': im.filepath, 'size': list(im.size), 'packed': bool(im.packed_file)}
print('===MATINSPECT===')
print(json.dumps({'objects': report, 'images': imgs}, indent=1, default=str))
