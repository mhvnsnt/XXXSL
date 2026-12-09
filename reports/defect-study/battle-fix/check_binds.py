"""Worst world*IBM deviation of a GLB vs the reference GLB. Usage:
check_binds.py ref.glb test.glb"""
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
    comp = {'SCALAR': 1, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[a['type']]
    return np.frombuffer(binc, dtype=np.float32, count=a['count'] * comp,
                         offset=st).reshape(a['count'], comp).astype(np.float64)

def trs(n):
    m = np.eye(4)
    if 'matrix' in n:
        return np.array(n['matrix']).reshape(4, 4).T
    t = n.get('translation', [0, 0, 0])
    q = n.get('rotation', [0, 0, 0, 1])
    s = n.get('scale', [1, 1, 1])
    x, y, z, w = q
    R = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)],
                  [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)],
                  [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
    m[:3, :3] = R * np.array(s)
    m[:3, 3] = t
    return m

def jwi(path):
    js, binc = load(path)
    nodes = js['nodes']
    parent = {}
    for i, n in enumerate(nodes):
        for c in n.get('children', []):
            parent[c] = i
    def world(i):
        m = trs(nodes[i])
        p = parent.get(i)
        return m if p is None else world(p) @ m
    out = {}
    for s in js['skins']:
        ibm = acc(js, binc, s['inverseBindMatrices'])
        for k, j in enumerate(s['joints']):
            out[nodes[j].get('name')] = world(j) @ ibm[k].reshape(4, 4).T
    return out

o = jwi(sys.argv[1])
n = jwi(sys.argv[2])
worst = sorted(((float(np.abs(o[k] - n[k]).max()), k) for k in o), reverse=True)
print(sys.argv[2], "worst:", [(k, round(w, 6)) for w, k in worst[:3]],
      "| joints > 1e-4:", sum(1 for w in worst if w[0] > 1e-4), "of", len(worst))
