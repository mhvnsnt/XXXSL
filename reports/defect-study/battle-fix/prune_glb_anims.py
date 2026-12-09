"""Prune glTF animation channels that are constant at the node's rest
value (NLA-bake fallout: the exporter samples every joint). JSON-only
edit — binary chunk is copied untouched; dropped samplers/accessors
simply become unreferenced. Usage: prune_glb_anims.py in.glb out.glb"""
import json, struct, sys
import numpy as np

src, dst = sys.argv[1], sys.argv[2]
d = open(src, 'rb').read()
assert d[:4] == b'glTF'
(jl,) = struct.unpack_from('<I', d, 12)
js = json.loads(d[20:20 + jl])
off = 20 + jl
(bl,) = struct.unpack_from('<I', d, off)
binc = d[off + 8: off + 8 + bl]

def acc(idx):
    a = js['accessors'][idx]
    bv = js['bufferViews'][a['bufferView']]
    st = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    comp = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]
    return np.frombuffer(binc, dtype=np.float32, count=a['count'] * comp,
                         offset=st).reshape(a['count'], comp).astype(np.float64)

TOL = 1e-5
for anim in js.get('animations', []):
    keep_channels, keep_samplers, remap = [], [], {}
    for ch in anim['channels']:
        s = anim['samplers'][ch['sampler']]
        vals = acc(s['output'])
        node = js['nodes'][ch['target']['node']]
        path = ch['target']['path']
        if path == 'weights':
            mesh = js['meshes'][node['mesh']] if 'mesh' in node else None
            rest = np.array(mesh.get('weights', [0.0] * (vals.shape[1]))) if mesh else None
            drop = rest is not None and np.abs(vals - rest).max() <= TOL
        else:
            rest = np.array(node.get(
                {'translation': 'translation', 'rotation': 'rotation',
                 'scale': 'scale'}[path],
                [0, 0, 0] if path == 'translation' else
                [0, 0, 0, 1] if path == 'rotation' else [1, 1, 1]), dtype=np.float64)
            dev = np.abs(vals - rest).max()
            if path == 'rotation':
                dev = min(dev, np.abs(vals + rest).max())
            drop = dev <= TOL
        if not drop:
            remap[ch['sampler']] = len(keep_samplers)
            keep_samplers.append(s)
            keep_channels.append({'sampler': remap[ch['sampler']],
                                  'target': ch['target']})
    print(f"{anim['name']}: channels {len(anim['channels'])} -> {len(keep_channels)}")
    anim['channels'] = keep_channels
    anim['samplers'] = keep_samplers

new_json = json.dumps(js, separators=(',', ':')).encode()
new_json += b' ' * ((4 - len(new_json) % 4) % 4)
out = b'glTF' + struct.pack('<II', 2, 12 + 8 + len(new_json) + 8 + len(binc))
out += struct.pack('<I', len(new_json)) + b'JSON' + new_json
out += struct.pack('<I', len(binc)) + b'BIN\x00' + binc
open(dst, 'wb').write(out)
print("wrote", dst, len(out))
