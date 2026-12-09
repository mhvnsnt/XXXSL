import struct, json, sys
import numpy as np

def load(p):
    d = open(p, 'rb').read()
    ln = struct.unpack('<I', d[12:16])[0]
    g = json.loads(d[20:20 + ln])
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

for p in sys.argv[1:]:
    g, bin_ = load(p)
    parent = {}
    for i, n in enumerate(g['nodes']):
        for c in n.get('children', []):
            parent[c] = i
    cache = {}
    def gm(idx):
        if idx in cache: return cache[idx]
        m = mat_of(g['nodes'][idx])
        if idx in parent: m = gm(parent[idx]) @ m
        cache[idx] = m
        return m
    bad = []
    for si, s in enumerate(g.get('skins', [])):
        a = g['accessors'][s['inverseBindMatrices']]
        bv = g['bufferViews'][a['bufferView']]
        start = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
        ibms = np.frombuffer(bin_[start:start + a['count'] * 64], dtype=np.float32).reshape(-1, 4, 4).transpose(0, 2, 1)
        for ji, node_idx in enumerate(s['joints']):
            dev = float(np.abs(ibms[ji].astype(np.float64) @ gm(node_idx) - np.eye(4)).max())
            if dev > 1e-3:
                bad.append((g['nodes'][node_idx].get('name'), round(dev, 3)))
    print(p.split('/')[-1], 'skins:', len(g.get('skins', [])), 'BAD IBM joints:', len(bad), bad[:12])
