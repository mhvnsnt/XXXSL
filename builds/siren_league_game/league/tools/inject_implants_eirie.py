#!/usr/bin/env python3
"""Transfer MTT_IO Breast Implants G9 variants (00-06) onto Eirie G8 pilot.

Cross-topology morph transfer:
  source surface = Genesis 9 neutral + Base Feminine body/head (female chest
                   the pack is authored for), implant deltas from pack DSFs
                   (exact modifier id / channel label read from file).
  target surface = Eirie pilot base + tpl_body_eirie + tpl_face_nanami
                   (her approved look; delta vectors stored as blendshape
                   targets on the pilot body mesh, all existing dials/bones
                   preserved, nothing stripped).
  correspondence = per-axis affine chest-frame alignment of source into
                   Eirie chest space (x: breast half-width ratio, y: height
                   ratio anchored at delta-peak height, z: back-plane to
                   apex depth ratio), then kNN inverse-distance (Gaussian)
                   interpolation of the delta field, distance fade,
                   Laplacian smoothing over target edges, mirror symmetry.
  delta magnitude scaled by uniform height ratio only (pack truth in cm,
                   not inflated by Eirie's larger chest depth).

Usage: python3 inject_implants_eirie.py [--sx 1.2] [--out path.glb]
Outputs GLB + implant_dials.json + creator_slider_snippet.json beside script
(unless --out given, JSON still beside script).
"""
import argparse, glob, hashlib, json, os, struct, sys
import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, '/home/hatch/workspace/genesis-wiring-dec17')
from maplib import load_glb, accessor, mesh_prims, load_dsf, dsf_morphs

HERE = os.path.dirname(os.path.abspath(__file__))
PILOT = '/home/hatch/workspace/genesis-wiring-dec17/out/creator_pilot_eirie_genesis_packs_compact.glb'
PACK = '/home/hatch/workspace/genesis-wiring-dec17/small/renderhub-breast-implants-g9'
G9_BASE = '/home/hatch/workspace/xxxsl-g9build/daz-lib/data/Daz 3D/Genesis 9/Base/Genesis9.dsf'
G9_FEM = '/home/hatch/workspace/xxxsl-g9build/daz-lib/data/Daz 3D/Genesis 9/Base/Morphs/Daz 3D/Base Feminine 9'

ap = argparse.ArgumentParser()
ap.add_argument('--sx', type=float, default=1.2, help='x chest-frame scale override')
ap.add_argument('--out', default=os.path.join(HERE, 'creator_pilot_eirie_implants_g9.glb'))
args = ap.parse_args()

# ---------- source surface (G9 female) ----------
src = np.array(load_dsf(G9_BASE)['geometry_library'][0]['vertices']['values'], float)
for rel in ('BaseFeminine_body_bs_Body.dsf', 'BaseFeminine_head_bs_Head.dsf'):
    for m in dsf_morphs(os.path.join(G9_FEM, rel)):
        d = m['deltas']; src[d[:, 0].astype(int)] += d[:, 1:]

# ---------- implant variants from pack DSFs (exact ids/labels) ----------
variants = []
for f in sorted(glob.glob(PACK + '/**/*.dsf', recursive=True)):
    for m in dsf_morphs(f):
        delta = np.zeros((len(src), 3))
        d = m['deltas']; delta[d[:, 0].astype(int)] = d[:, 1:]
        variants.append(dict(file=os.path.basename(f), modifier_id=m['id'],
                             label=m['label'], min=m['min'], max=m['max'],
                             n_deltas=int(len(d)), delta=delta))
variants.sort(key=lambda v: v['label'])
assert [v['label'] for v in variants] == [f'BREAST IMPLANT 0{i}' for i in range(7)], \
    [v['label'] for v in variants]
print('variants:', [(v['label'], 'id=' + str(v['modifier_id']), v['n_deltas']) for v in variants])

# ---------- target surface (Eirie morphed) ----------
j, buf = load_glb(PILOT)
mesh = j['meshes'][0]
prims = mesh_prims(j, buf, 0)
pos = np.vstack([p for p, t in prims]) * 100.0          # cm
eir = pos.copy()
for name in ('tpl_body_eirie', 'tpl_face_nanami'):
    eir += np.vstack([t[name] for p, t in prims]) * 100.0
slices, off = [], 0
for p, t in prims:
    slices.append((off, off + len(p))); off += len(p)
# target edges (per primitive, from index accessors) for smoothing
edges = []
for (a, b), pr in zip(slices, mesh['primitives']):
    idx = accessor(j, buf, pr['indices']).ravel().astype(int) + a
    tri = idx.reshape(-1, 3)
    e = np.vstack([tri[:, [0, 1]], tri[:, [1, 2]], tri[:, [2, 0]]])
    edges.append(e)
edges = np.unique(np.sort(np.vstack(edges), axis=1), axis=0)
print('target verts', len(eir), 'edges', len(edges), 'existing dials',
      len(mesh['extras']['targetNames']))

# ---------- chest-frame affine alignment ----------
def band(P, ylo, yhi, xmax=24):
    return P[(P[:, 1] > ylo) & (P[:, 1] < yhi) & (np.abs(P[:, 0]) < xmax)]
src_band, eir_band = band(src, 108, 140), band(eir, 108, 145)
src_apex_z, eir_apex_z = src_band[:, 2].max(), eir_band[:, 2].max()
src_back = np.percentile(band(src, 108, 140, 15)[:, 2], 5)
eir_back = np.percentile(band(eir, 108, 145, 15)[:, 2], 5)
sz = (eir_apex_z - eir_back) / (src_apex_z - src_back)
tz = eir_back - sz * src_back
height_ratio = eir[:, 1].max() / src[:, 1].max()
sy = height_ratio
# anchor y at implant delta-peak height (mean over variants) -> Eirie apex height
peak_y_src = np.mean([src[np.linalg.norm(v['delta'], axis=1).argmax(), 1] for v in variants])
eir_apex_y = eir_band[eir_band[:, 2].argmax(), 1]
ty = eir_apex_y - sy * peak_y_src
sx = args.sx
print(f'alignment sx={sx} sy={sy:.3f} ty={ty:.2f} sz={sz:.3f} tz={tz:.2f} '
      f'height_ratio={height_ratio:.3f} src_apex_z={src_apex_z:.1f} eir_apex_z={eir_apex_z:.1f} '
      f'peak_y_src={peak_y_src:.1f} eir_apex_y={eir_apex_y:.1f}')

src_t = src * np.array([sx, sy, sz]) + np.array([0.0, ty, tz])

# source subset: chest/upper torso only (delta field support + zero surround)
smask = (src[:, 1] > 88) & (src[:, 1] < 156) & (np.abs(src[:, 0]) < 36)
src_sub = src_t[smask]
tree = cKDTree(src_sub)

# target subset: where a chest delta may land
tmask = (eir[:, 1] > 92) & (eir[:, 1] < 154) & (np.abs(eir[:, 0]) < 32)
tidx = np.where(tmask)[0]
dist, nn = tree.query(eir[tidx], k=12)
sigma = 1.6  # cm, in aligned chest space
w = np.exp(-(dist ** 2) / (2 * sigma ** 2))
w /= w.sum(axis=1, keepdims=True)
# fade out where target surface is far from aligned source surface
fade = np.clip((10.0 - dist[:, 0]) / 4.0, 0.0, 1.0)
fade = fade * fade * (3 - 2 * fade)  # smoothstep 6cm->10cm
print(f'target chest verts {len(tidx)} NN dist cm mean {dist[:,0].mean():.2f} '
      f'p95 {np.percentile(dist[:,0],95):.2f} max {dist[:,0].max():.2f}')

# mirror counterpart lookup for symmetry enforcement
mtree = cKDTree(eir * np.array([-1.0, 1.0, 1.0]))
mdist, midx = mtree.query(eir, k=1)
print(f'mirror match dist cm mean {mdist.mean():.3f} p95 {np.percentile(mdist,95):.3f} max {mdist.max():.3f}')

def smooth(delta, iters=2, lam=0.35):
    deg = np.zeros(len(delta)); np.add.at(deg, edges[:, 0], 1); np.add.at(deg, edges[:, 1], 1)
    for _ in range(iters):
        acc = np.zeros_like(delta)
        np.add.at(acc, edges[:, 0], delta[edges[:, 1]])
        np.add.at(acc, edges[:, 1], delta[edges[:, 0]])
        avg = acc / np.maximum(deg, 1)[:, None]
        delta = delta + lam * (avg - delta) * (deg > 0)[:, None]
    return delta

results = []
for v in variants:
    dsub = v['delta'][smask] * height_ratio
    interp = np.einsum('nk,nkd->nd', w, dsub[nn]) * fade[:, None]
    delta = np.zeros((len(eir), 3)); delta[tidx] = interp
    delta = smooth(delta)
    # enforce mirror symmetry (dx negated on mirrored side)
    mir = delta[midx] * np.array([-1.0, 1.0, 1.0])
    delta = 0.5 * (delta + mir)
    mag = np.linalg.norm(delta, axis=1)
    src_mag = np.linalg.norm(v['delta'], axis=1)
    active = mag > 0.1
    # mapping error over verts that actually receive a meaningful delta
    err = dist[:, 0][mag[tidx] > 0.1]
    stats = dict(label=v['label'], modifier_id=v['modifier_id'], file=v['file'],
                 channel_min=v['min'], channel_max=v['max'], source_deltas=v['n_deltas'],
                 source_max_delta_cm=round(float(src_mag.max()), 2),
                 eirie_max_delta_cm=round(float(mag.max()), 2),
                 eirie_verts_over_0p1cm=int(active.sum()),
                 eirie_verts_over_2cm=int((mag > 2).sum()),
                 mapping_err_cm_mean=round(float(err.mean()), 2) if len(err) else None,
                 mapping_err_cm_p95=round(float(np.percentile(err, 95)), 2) if len(err) else None,
                 mapping_err_cm_max=round(float(err.max()), 2) if len(err) else None,
                 apex_z_after_cm=round(float((eir + delta)[
                     (eir[:, 1] > 108) & (eir[:, 1] < 145) & (np.abs(eir[:, 0]) < 24), 2].max()), 1))
    print(stats)
    results.append((v, delta, stats))

# ---------- inject as new blendshape targets on body mesh ----------
new_buf = bytearray(buf)
def add_accessor(arr_m):
    while len(new_buf) % 4: new_buf.append(0)
    start = len(new_buf); data = arr_m.astype('<f4').tobytes(); new_buf.extend(data)
    j['bufferViews'].append(dict(buffer=0, byteOffset=start, byteLength=len(data)))
    j['accessors'].append(dict(bufferView=len(j['bufferViews']) - 1, componentType=5126,
                               count=len(arr_m), type='VEC3',
                               min=arr_m.min(axis=0).tolist(), max=arr_m.max(axis=0).tolist()))
    return len(j['accessors']) - 1

names = mesh['extras']['targetNames']
for v, delta, stats in results:
    assert v['label'] not in names
    disp = delta / 100.0  # cm -> m
    for (a, b), pr in zip(slices, mesh['primitives']):
        pr.setdefault('targets', []).append(dict(POSITION=add_accessor(disp[a:b])))
    names.append(v['label'])
mesh['weights'] = mesh.get('weights', [0.0] * (len(names) - len(results))) + [0.0] * len(results)
j['buffers'][0]['byteLength'] = len(new_buf)
js = json.dumps(j, separators=(',', ':')).encode()
while len(js) % 4: js += b' '
while len(new_buf) % 4: new_buf.append(0)
out = struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(new_buf))
out += struct.pack('<II', len(js), 0x4E4F534A) + js
out += struct.pack('<II', len(new_buf), 0x004E4942) + bytes(new_buf)
open(args.out, 'wb').write(out)
print('GLB', args.out, len(out), hashlib.sha256(out).hexdigest())
print('dials now', len(names), names[-7:])

meta = dict(alignment=dict(sx=sx, sy=round(float(sy), 4), ty_cm=round(float(ty), 2),
                           sz=round(float(sz), 4), tz_cm=round(float(tz), 2),
                           height_ratio_delta_scale=round(float(height_ratio), 4),
                           idw_k=12, idw_sigma_cm=sigma, fade_cm=[6, 10],
                           smoothing='2x Laplacian lambda 0.35', symmetry='mirror-averaged'),
            glb=os.path.basename(args.out), glb_bytes=len(out),
            glb_sha256=hashlib.sha256(out).hexdigest(),
            variants=[s for _, _, s in results])
json.dump(meta, open(os.path.join(HERE, 'implant_dials.json'), 'w'), indent=1)

# creator slider snippet matching player_creator.json body_sliders format
snippet = dict(_about='Append to body_sliders in player_creator.json. Keys are blendshape '
                      'target names on creator_pilot_eirie_implants_g9.glb (Eirie pilot + '
                      'MTT_IO Breast Implants G9 transferred). Exact pack channel labels; '
                      'BREAST IMPLANT 06 source modifier id is IMPLANTS (pack mismatch). '
                      'Presets 00-06 in pack set one variant on, rest off; preset 05 uses 0.9310345.',
               body_sliders=[dict(id='breast_implant_0%d' % i,
                                  label=f'BREAST IMPLANT 0{i} (G9 pack on Eirie)',
                                  group='Breast Implants G9 on Eirie',
                                  key=f'BREAST IMPLANT 0{i}', min=0.0, max=1.0)
                             for i in range(7)])
json.dump(snippet, open(os.path.join(HERE, 'creator_slider_snippet.json'), 'w'), indent=1)
print('wrote implant_dials.json, creator_slider_snippet.json')
