import struct, json, sys
import numpy as np

def load(p):
    d = open(p, 'rb').read()
    ln = struct.unpack('<I', d[12:16])[0]
    g = json.loads(d[20:20+ln])
    off = 20 + ln
    bln = struct.unpack('<I', d[off:off + 4])[0]
    return g, d[off + 8:off + 8 + bln]

def mat_of(node):
    if 'matrix' in node:
        return np.array(node['matrix'], dtype=np.float64).reshape(4, 4).T
    T = np.eye(4)
    if 'translation' in node: T[:3, 3] = node['translation']
    R = np.eye(4)
    if 'rotation' in node:
        x, y, z, w = node['rotation']
        R[:3, :3] = np.array([
            [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
            [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
            [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
    S = np.diag(list(node.get('scale', [1, 1, 1])) + [1.0])
    return T @ R @ S

def acc_mat(g, bin_, idx):
    a = g['accessors'][idx]
    bv = g['bufferViews'][a['bufferView']]
    start = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    return np.frombuffer(bin_[start:start + a['count'] * 64], dtype=np.float32).reshape(-1, 4, 4).transpose(0, 2, 1)

p = sys.argv[1]
names = sys.argv[2:]
g, bin_ = load(p)
parent = {}
for i, n in enumerate(g['nodes']):
    for c in n.get('children', []):
        parent[c] = i

def global_mat(idx):
    m = np.eye(4)
    chain = []
    cur = idx
    while cur is not None:
        chain.append(cur)
        cur = parent.get(cur)
    for cur in reversed(chain):
        m = m @ mat_of(g['nodes'][cur])
    return m

name2idx = {n.get('name'): i for i, n in enumerate(g['nodes'])}
skin = g['skins'][0]
ibms = acc_mat(g, bin_, skin['inverseBindMatrices'])
for nm in names:
    idx = name2idx.get(nm)
    if idx is None:
        print(nm, 'NOT FOUND'); continue
    gm = global_mat(idx)
    ji = skin['joints'].index(idx) if idx in skin['joints'] else None
    print(f"{nm}: node={idx} joint#={ji}")
    print("  global rest pos:", np.round(gm[:3, 3], 3))
    if ji is not None:
        prod = ibms[ji] @ gm
        print("  IBM x global = I? max dev:", float(np.abs(prod - np.eye(4)).max()))
    # scene root transform chain
    chain = []
    cur = idx
    while cur is not None:
        chain.append((cur, g['nodes'][cur].get('name')))
        cur = parent.get(cur)
    print("  chain:", list(reversed(chain)))
print("scene roots:", g['scenes'][0]['nodes'], [g['nodes'][i].get('name') for i in g['scenes'][0]['nodes']])
for i in g['scenes'][0]['nodes']:
    print(" root node", i, g['nodes'][i].get('name'), "T", g['nodes'][i].get('translation'), "R", g['nodes'][i].get('rotation'), "S", g['nodes'][i].get('scale'))
