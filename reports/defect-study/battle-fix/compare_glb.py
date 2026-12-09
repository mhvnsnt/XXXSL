"""Compare two GLBs: skins (joint names + inverse bind matrices), meshes
(morph counts), images, node rest TRS, animations."""
import json, struct, sys, base64
import numpy as np

def load(path):
    d = open(path, 'rb').read()
    assert d[:4] == b'glTF'
    (jl,) = struct.unpack_from('<I', d, 12)
    js = json.loads(d[20:20 + jl])
    off = 20 + jl
    (bl,) = struct.unpack_from('<I', d, off)
    binc = d[off + 8: off + 8 + bl]
    return js, binc

def acc_data(js, binc, idx):
    a = js['accessors'][idx]
    bv = js['bufferViews'][a['bufferView']]
    start = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    n = a['count']
    t = a['type']
    comp = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[t]
    dt = {5126: np.float32, 5123: np.uint16, 5125: np.uint32}[a['componentType']]
    return np.frombuffer(binc, dtype=dt, count=n * comp, offset=start).reshape(n, comp)

old, ob = load(sys.argv[1])
new, nb = load(sys.argv[2])

def skin_info(js, binc):
    out = {}
    for s in js.get('skins', []):
        names = [js['nodes'][j].get('name') for j in s['joints']]
        ibm = acc_data(js, binc, s['inverseBindMatrices']).astype(np.float64)
        out[s.get('name')] = (names, ibm)
    return out

so, sn = skin_info(old, ob), skin_info(new, nb)
for k in so:
    names_o, ibm_o = so[k]
    names_n, ibm_n = sn[k]
    same_names = names_o == names_n
    maxdiff = float(np.abs(ibm_o - ibm_n).max()) if same_names else -1
    print(f"skin {k}: joints {len(names_o)} -> {len(names_n)}  names identical: {same_names}  IBM max abs diff: {maxdiff:.2e}")

def mesh_info(js):
    return {m.get('name'): max(len(p.get('targets', [])) for p in m['primitives']) for m in js.get('meshes', [])}
mo, mn = mesh_info(old), mesh_info(new)
print("meshes morphs identical:", mo == mn, mn)

def node_trs(js):
    return {n.get('name'): (n.get('translation'), n.get('rotation'), n.get('scale')) for n in js['nodes']}
no_, nn = node_trs(old), node_trs(new)
diffs = [k for k in no_ if no_[k] != nn.get(k)]
print(f"nodes: {len(no_)} -> {len(nn)}; rest TRS diffs: {len(diffs)}", diffs[:8])
print("images:", len(old.get('images', [])), "->", len(new.get('images', [])))
print("materials:", len(old.get('materials', [])), "->", len(new.get('materials', [])))
for a in new.get('animations', []):
    chans = len(a['channels'])
    samplers = a['samplers']
    maxin = 0.0
    print("anim:", a.get('name'), "channels:", chans)
print("old animations:", [a.get('name') for a in old.get('animations', [])])
