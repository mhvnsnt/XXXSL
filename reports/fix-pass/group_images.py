# For each material on named meshes: walk the WHOLE node tree (incl. inside groups)
# and list every TEX_IMAGE (image name + colorspace + which UV layer its Vector chain
# resolves to), plus group names encountered. This recovers the maker's real
# diffuse/normal/roughness maps from custom DAZ/esf shader groups.
import bpy, sys, json

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
want = set(argv)

def uv_layer_of(texnode, nt, seen=None):
    """Follow Vector input back through mapping/reroute nodes to a UVMAP node."""
    if seen is None: seen = set()
    sock = texnode.inputs.get('Vector')
    if not sock or not sock.links: return None
    n = sock.links[0].from_node
    while n is not None and id(n) not in seen:
        seen.add(id(n))
        if n.type == 'UVMAP':
            return n.uv_map
        nxt = None
        for inp in n.inputs:
            if inp.links:
                nxt = inp.links[0].from_node
                break
        n = nxt
    return None

def walk(nt, prefix, out, depth=0):
    if depth > 4 or nt is None: return
    for n in nt.nodes:
        if n.type == 'TEX_IMAGE' and n.image:
            out.append({'img': n.image.name, 'cs': n.image.colorspace_settings.name,
                        'uv': uv_layer_of(n, nt), 'via': prefix})
        if n.type == 'GROUP' and n.node_tree:
            walk(n.node_tree, prefix + '/' + n.node_tree.name, out, depth + 1)

report = {}
for ob in bpy.data.objects:
    if ob.type != 'MESH': continue
    if want and ob.name not in want: continue
    mats = {}
    for ms in ob.data.materials:
        if ms is None or not ms.use_nodes: continue
        imgs = []
        walk(ms.node_tree, '', imgs)
        # dedupe keep order
        seen = set(); uniq = []
        for i in imgs:
            k = (i['img'], i['uv'])
            if k not in seen:
                seen.add(k); uniq.append(i)
        mats[ms.name] = uniq
    if mats:
        report[ob.name] = {'uv_layers': [u.name for u in ob.data.uv_layers], 'mats': mats}
print('===GROUPIMAGES===')
print(json.dumps(report, indent=1, default=str))
