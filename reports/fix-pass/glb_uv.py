import struct, json, sys
import numpy as np

def load(p):
    d = open(p, 'rb').read()
    ln = struct.unpack('<I', d[12:16])[0]
    g = json.loads(d[20:20+ln])
    off = 20 + ln
    bln = struct.unpack('<I', d[off:off + 4])[0]
    bin_ = d[off + 8:off + 8 + bln]
    return g, bin_

def acc_data(g, bin_, idx):
    a = g['accessors'][idx]
    bv = g['bufferViews'][a['bufferView']]
    start = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    ncomp = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]
    dt = {5126: np.float32, 5123: np.uint16, 5125: np.uint32, 5121: np.uint8}[a['componentType']]
    stride = bv.get('byteStride')
    raw = bin_[start:start + bv['byteLength']]
    if stride and stride != ncomp * np.dtype(dt).itemsize:
        arr = np.lib.stride_tricks.as_strided(
            np.frombuffer(raw, dtype=np.uint8),
            shape=(a['count'], stride))[:, :ncomp * np.dtype(dt).itemsize]
        return np.ascontiguousarray(arr).view(dt).reshape(a['count'], ncomp)
    return np.frombuffer(raw, dtype=dt, count=a['count'] * ncomp).reshape(a['count'], ncomp)

for p in sys.argv[1:]:
    g, bin_ = load(p)
    print("=" * 90)
    print(p)
    for mi, mesh in enumerate(g.get('meshes', [])):
        for pi, pr in enumerate(mesh['primitives']):
            at = pr['attributes']
            line = [f"mesh[{mi}] {mesh.get('name')} prim{pi} mat={pr.get('material')}"]
            for uvn in sorted(k for k in at if k.startswith('TEXCOORD')):
                uv = acc_data(g, bin_, at[uvn])
                line.append(f"{uvn}: u[{uv[:,0].min():.2f},{uv[:,0].max():.2f}] v[{uv[:,1].min():.2f},{uv[:,1].max():.2f}]")
            pos = acc_data(g, bin_, at['POSITION'])
            line.append(f"posY[{pos[:,1].min():.2f},{pos[:,1].max():.2f}]")
            print("  " + " | ".join(line))
