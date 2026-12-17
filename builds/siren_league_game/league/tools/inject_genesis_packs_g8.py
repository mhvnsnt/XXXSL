"""Append Genesis 8 pack morphs as blendshape targets to creator pilot GLB.
Mapping: pilot body verts are exact neutral G8F positions -> NN to base DSF."""
import json, struct, glob, hashlib
import numpy as np
from scipy.spatial import cKDTree
from maplib import *

SRC = '/home/hatch/workspace/xxxsl-game/siren_league_game/models/creator_pilot_eirie.glb'
DST = 'out/creator_pilot_eirie_genesis_packs.glb'
d = load_dsf('/home/hatch/workspace/xxxsl-eirie-build/daz-lib/data/DAZ 3D/Genesis 8/Female/Genesis8Female.dsf')
base = np.array(d['geometry_library'][0]['vertices']['values'])
j, buf = load_glb(SRC)
mesh = j['meshes'][0]
prims = mesh_prims(j, buf, 0)
pos = np.vstack([p for p, t in prims]) * 100
dist, mapping = cKDTree(base).query(pos)
print('mapping dist max cm', dist.max(), 'distinct', len(set(mapping.tolist())))
assert dist.max() < 0.05

patterns = ['big/renderhub-fitness-body-morph-g8/**/*.dsf',
            'big/renderhub-ginzyu-genesis-8-female/**/*.dsf',
            'big/renderhub-vfox-samantha-genesis-8-female/**/*.dsf',
            'small/renderhub-itf-dev-kit-g8f/**/Explode*.dsf']
new_morphs = []
for pat in patterns:
    for p in sorted(glob.glob(pat, recursive=True)):
        for m in dsf_morphs(p):
            if len(m['deltas']):
                new_morphs.append(m)
print('new morphs', [m['id'] for m in new_morphs])

# per-primitive vertex slices
slices, off = [], 0
for p, t in prims:
    slices.append((off, off + len(p))); off += len(p)

new_buf = bytearray(buf)
def add_accessor(arr):
    """arr float32 Nx3 -> accessor index"""
    while len(new_buf) % 4: new_buf.append(0)
    start = len(new_buf)
    data = arr.astype('<f4').tobytes()
    new_buf.extend(data)
    j['bufferViews'].append(dict(buffer=0, byteOffset=start, byteLength=len(data)))
    j['accessors'].append(dict(bufferView=len(j['bufferViews']) - 1, componentType=5126,
                               count=len(arr), type='VEC3',
                               min=arr.min(axis=0).tolist(), max=arr.max(axis=0).tolist()))
    return len(j['accessors']) - 1

names = mesh.setdefault('extras', {}).setdefault('targetNames', [])
for m in new_morphs:
    delta = np.zeros((16556, 3))
    for r in m['deltas']:
        delta[int(r[0])] = r[1:4]
    disp_glb = delta[mapping] / 100.0  # cm->m, axes same (validated)
    for (a, b), pr in zip(slices, mesh['primitives']):
        acc = add_accessor(disp_glb[a:b])
        pr.setdefault('targets', []).append(dict(POSITION=acc))
    names.append(m['id'])
mesh['weights'] = mesh.get('weights', [0.0] * (len(names) - len(new_morphs))) + [0.0] * len(new_morphs)
j['buffers'][0]['byteLength'] = len(new_buf)

js = json.dumps(j, separators=(',', ':')).encode()
while len(js) % 4: js += b' '
while len(new_buf) % 4: new_buf.append(0)
out = struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(new_buf))
out += struct.pack('<II', len(js), 0x4E4F534A) + js
out += struct.pack('<II', len(new_buf), 0x004E4942) + bytes(new_buf)
open(DST, 'wb').write(out)
print(DST, len(out), hashlib.sha256(out).hexdigest())
json.dump([dict(id=m['id'], label=m['label'], min=m['min'], max=m['max'],
                deltas=int(len(m['deltas']))) for m in new_morphs],
          open('out/g8_pack_dials.json', 'w'), indent=1)
