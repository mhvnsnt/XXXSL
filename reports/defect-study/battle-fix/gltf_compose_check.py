"""Pure glTF-semantics check: compose node worlds from rest TRS +
animation channel values at a given time, skin the meshes, and
report bounds + key joint positions. Splits 'bad GLB' from 'bad
engine replay'. Usage: gltf_compose_check.py file.glb Clip frac"""
import json, struct, sys
import numpy as np

def load(p):
    d = open(p, 'rb').read()
    (l,) = struct.unpack_from('<I', d, 12)
    js = json.loads(d[20:20 + l])
    off = 20 + l
    (bl,) = struct.unpack_from('<I', d, off)
    return js, d[off + 8: off + 8 + bl]

def acc(js, binc, idx):
    a = js['accessors'][idx]
    bv = js['bufferViews'][a['bufferView']]
    st = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    comp = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[a['type']]
    dt = {5126: np.float32, 5123: np.uint16, 5125: np.uint32,
          5121: np.uint8, 5120: np.int8, 5122: np.int16}[a['componentType']]
    return np.frombuffer(binc, dtype=dt, count=a['count'] * comp,
                         offset=st).reshape(a['count'], comp).astype(np.float64)

def quat_mat(q):
    x, y, z, w = q
    return np.array([
        [1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)],
        [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)],
        [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])

def trs_mat(t, q, s):
    m = np.eye(4)
    m[:3, :3] = quat_mat(q) * np.array(s)
    m[:3, 3] = t
    return m

def node_local(n):
    if 'matrix' in n:
        return np.array(n['matrix']).reshape(4, 4).T
    return trs_mat(n.get('translation', [0, 0, 0]),
                   n.get('rotation', [0, 0, 0, 1]),
                   n.get('scale', [1, 1, 1]))

path, clip, frac = sys.argv[1], sys.argv[2], float(sys.argv[3])
js, binc = load(path)
nodes = js['nodes']
anim = next(a for a in js['animations'] if a['name'] == clip)
# channel values at nearest key to frac * duration
overrides = {}
duration = 0.0
for ch in anim['channels']:
    s = anim['samplers'][ch['sampler']]
    times = acc(js, binc, s['input']).flatten()
    vals = acc(js, binc, s['output'])
    duration = max(duration, float(times.max()))
    t_target = frac * duration
    k = int(np.argmin(np.abs(times - t_target)))
    overrides.setdefault(ch['target']['node'], {})[ch['target']['path']] = vals[k]

locals_ = []
for i, n in enumerate(nodes):
    t = n.get('translation', [0, 0, 0])
    q = n.get('rotation', [0, 0, 0, 1])
    s = n.get('scale', [1, 1, 1])
    if i in overrides:
        o = overrides[i]
        if 'translation' in o:
            t = o['translation']
        if 'rotation' in o:
            q = o['rotation']
        if 'scale' in o:
            s = o['scale']
    locals_.append(trs_mat(t, q, s))

parent = {}
for i, n in enumerate(nodes):
    for c in n.get('children', []):
        parent[c] = i
world = [None] * len(nodes)
def get_world(i):
    if world[i] is None:
        world[i] = locals_[i] if i not in parent else get_world(parent[i]) @ locals_[i]
    return world[i]
for i in range(len(nodes)):
    get_world(i)

name2idx = {n.get('name'): i for i, n in enumerate(nodes)}
for bn in ('toe.R', 'toe.L', 'forearm.R', 'hand.R', 'foot.R', 'hip', 'head'):
    w = get_world(name2idx[bn])
    print(f"{bn}: world origin {w[:3,3].round(3)}")

# skin the body mesh and report bounds
for i, n in enumerate(nodes):
    if 'mesh' not in n or 'skin' not in n:
        continue
    mesh = js['meshes'][n['mesh']]
    skin = js['skins'][n['skin']]
    ibm = acc(js, binc, skin['inverseBindMatrices'])
    jw = [get_world(j) @ ibm[k].reshape(4, 4).T for k, j in enumerate(skin['joints'])]
    for prim in mesh['primitives']:
        if 'JOINTS_0' not in prim['attributes']:
            continue
        pos = acc(js, binc, prim['attributes']['POSITION'])
        joints = acc(js, binc, prim['attributes']['JOINTS_0']).astype(int)
        weights = acc(js, binc, prim['attributes']['WEIGHTS_0'])
        v = np.zeros_like(pos)
        for c in range(4):
            M = np.array([jw[x] for x in joints[:, c]])
            v += (np.einsum('nij,nj->ni', M[:, :3, :3], pos) + M[:, :3, 3]) * weights[:, c][:, None]
        print(f"mesh {mesh.get('name')} prim mat={prim.get('material')} "
              f"skinned bounds min {v.min(axis=0).round(2)} max {v.max(axis=0).round(2)}")
