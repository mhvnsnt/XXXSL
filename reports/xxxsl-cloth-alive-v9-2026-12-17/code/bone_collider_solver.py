#!/usr/bin/env python3
"""Bone-collider + skin-vertex-mesh cloth collision solver (v9).

Technique from user video 'Adding Cloth Physics to my Game Character'
(youtube shorts xdL7Vr-6qNg, #jiggle #clothphysics) + industry standard
(Unity Cloth capsule colliders, Unreal Chaos cloth bone colliders,
VRM springBone sphere colliders, Marvelous/Vellum skin collision):
1) Bone colliders: capsule per bone segment (parent->bone) with radius
   fitted per body region, driven by animated bone poses every frame.
   Cloth particles projected out of capsules (broad, stable, cheap).
2) Skin vertex-mesh collision: dense samples of the actual morphed skin
   triangles, skinned per frame, signed pushout along skin normal
   (exact surface, catches what capsules miss: bust, hips, crotch).
Both run as solver passes over the v8 XPBD cloth/hair frames; worn
phases only for garments (off-body pile/ball must not be pushed).
"""
import json, os, sys
import numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cloth_xpbd_real import ROOT, load_glb
import cloth_xpbd_v8 as v8

RADIUS = [  # (substring, radius m) fitted to Eirie regions
    ('Thigh', .062), ('Shin', .042), ('Foot', .045), ('Toe', .030),
    ('hip', .105), ('abdomen', .100), ('chest', .108), ('neck', .055),
    ('head', .088), ('Shldr', .060), ('Forearm', .045), ('Hand', .040),
    ('Index', .012), ('Mid', .012), ('Ring', .012), ('Pinky', .011),
    ('Thumb', .014), ('pectoral', .055), ('glute', .060),
]
def radius(name):
    for k, r in RADIUS:
        if k in name: return r
    return None

def bone_capsules():
    j, _ = load_glb(os.path.join(v8.MODELS, 'eirie_live_baked.glb'))
    joints = j['skins'][0]['joints']
    names = [j['nodes'][k].get('name', '') for k in joints]
    parent = {}
    for ni, node in enumerate(j['nodes']):
        for c in node.get('children', []): parent[c] = ni
    poses = np.fromfile(os.path.join(ROOT, 'bone_poses_v7.bin'),
                        dtype=np.float32).reshape(-1, 188, 4, 4).astype(np.float64)
    bone_pos = poses[:, :, 3, :3]  # holder-space translations
    caps = []
    for bi, node in enumerate(joints):
        r = radius(names[bi])
        p = parent.get(node)
        if r is None or p not in joints: continue
        caps.append((names[bi], joints.index(p), bi, r))
    return names, bone_pos, caps

def project_capsules(x, bone_pos_f, caps, clearance=0.004):
    moved = 0
    for name, pa, bi, r in caps:
        a, b = bone_pos_f[pa], bone_pos_f[bi]
        ab = b - a; L2 = ab @ ab
        if L2 < 1e-9: continue
        t = np.clip(((x - a) @ ab) / L2, 0, 1)
        closest = a + np.outer(t, ab)
        d = x - closest; dist = np.linalg.norm(d, axis=1)
        need = r + clearance
        bad = dist < need
        if bad.any():
            push = d[bad] / np.maximum(dist[bad], 1e-6)[:, None] * (need - dist[bad])[:, None]
            x[bad] += push; moved += int(bad.sum())
    return moved

def main():
    names, bone_pos, caps = bone_capsules()
    print('bone colliders', len(caps), [c[0] for c in caps], flush=True)
    body_p, body_n, body_j, body_w = v8.dense_body_surface()
    # subsample skin for solver pass speed, keep exact normals
    sel = np.random.default_rng(3).choice(len(body_p), 40000, replace=False)
    body_p, body_n, body_j, body_w = body_p[sel], body_n[sel], body_j[sel], body_w[sel]
    S_all = v8.skinning_matrices()
    meta = json.load(open(os.path.join(ROOT, 'cloth_v8_meta.json')))
    worn = {'top': lambda t: t < 20 or t >= 24,
            'pants': lambda t: t < 12 or t >= 24,
            'hair': lambda t: True}
    metrics = {}
    for name in ('top', 'pants'):
        nv = meta['hair']['verts'] if name == 'hair' else meta['garments'][name]['verts']
        data = np.fromfile(os.path.join(ROOT, f'cloth_v8_{name}_frames.bin'),
                           dtype=np.float32).reshape(-1, nv, 3).astype(np.float64)
        before = after = cap_moved = 0
        for f in range(len(data)):
            t = f / 20.0
            if not worn[name](t): continue
            x = data[f]
            sp = v8.skin(body_p, body_j, body_w, S_all[f])
            tree = cKDTree(sp)
            d, nn = tree.query(x)
            signed = np.einsum('ij,ij->i', x - sp[nn], body_n[nn])
            before += int((signed < 0.002).sum())
            cap_moved += project_capsules(x, bone_pos[f], caps)
            # skin vertex-mesh signed pushout (2 passes)
            for _ in range(2):
                d, nn = tree.query(x)
                signed = np.einsum('ij,ij->i', x - sp[nn], body_n[nn])
                bad = signed < 0.003
                if bad.any():
                    x[bad] += body_n[nn[bad]] * (0.003 - signed[bad])[:, None]
            d, nn = tree.query(x)
            signed = np.einsum('ij,ij->i', x - sp[nn], body_n[nn])
            after += int((signed < 0.002).sum())
            data[f] = x
        data.astype(np.float32).tofile(os.path.join(ROOT, f'cloth_v9_{name}_frames.bin'))
        metrics[name] = dict(verts=int(nv), frames=len(data),
                             skin_inside_before=before, skin_inside_after=after,
                             capsule_pushes=cap_moved)
        print(name, metrics[name], flush=True)
    json.dump(dict(bone_colliders=[c[0] for c in caps], metrics=metrics),
              open(os.path.join(ROOT, 'cloth_v9_collider_metrics.json'), 'w'), indent=1)

if __name__ == '__main__':
    main()
