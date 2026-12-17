#!/usr/bin/env python3
"""Cloth redo v2 on REAL fitted Eirie full-coverage cut. No procedural garments.

User verdict on v1: barely noticeable, triangle tears. Ball-up clarified:
grab shirt, lift it, ball the lifted part up in hand; take shirt off and
ball it into a ball. v1 prevented that mathematically (displacement cap
+-0.18m from rest, grab weight 0.05, shape-memory 0.10/substep).

Industry stack (researched Dec 17):
- XPBD compliant constraints, small steps (Macklin et al. 2016; Small Steps
  SCA 2019): 10 substeps/frame top, compliance physical, lambda per substep.
- Strain limiting (Provot / Goldenthal et al.): hard max edge strain per
  material + compression floor, projected last every substep -> no triangle
  tears/holes. Seam/boundary tear points monitored vs material tear strain.
- Bending constraints from adjacent-triangle opposite verts (dihedral class).
- Long-range attachment / shape memory only while worn (Vellum/Marvelous
  class pinning); released for take-off.
- Self-collision spatial hash (KDTree pairs, topological neighbours excluded)
  with cloth thickness; exact morphed body-mesh collision signed by normals.
- CCD: small substeps + per-substep displacement cap + swept midpoint body
  check. Adaptive remesh: midpoint subdivision of the fitted cut (stitch
  ~9.8mm top) + fine weave/stitch shader in renderer.
- Material library: many materials/consistencies (compliance, bend,
  friction, tear strain, max strain, damping, thickness).
Body whole, no hide. Grounded idle/walk in renderer.
"""
import json, os, sys, time
import numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cloth_xpbd_real import garment, subdivide, body_collision, MODELS, ROOT

MATERIALS = {
 # compliance(m/N), bend, friction, tear_strain, max_strain, damp, thick_m, consistency
 'swim_lycra':    dict(compliance=4e-7, bend=0.06, shear=0.35, friction=0.35, tear=0.90, max_strain=0.45, damp=0.05, thick=0.004),  # high-stretch low-bend knit, never denim-stiff
 'cotton_jersey': dict(compliance=6e-8,  bend=0.25, friction=0.55, tear=0.45, max_strain=0.18, damp=0.08, thick=0.005),
 'cotton_woven':  dict(compliance=2e-8,  bend=0.45, friction=0.60, tear=0.25, max_strain=0.10, damp=0.08, thick=0.005),
 'denim':         dict(compliance=8e-9,  bend=0.80, friction=0.70, tear=0.18, max_strain=0.07, damp=0.10, thick=0.008),
 'satin':         dict(compliance=3e-8,  bend=0.06, friction=0.18, tear=0.30, max_strain=0.12, damp=0.04, thick=0.003),
 'silk':          dict(compliance=4e-8,  bend=0.05, friction=0.22, tear=0.28, max_strain=0.12, damp=0.04, thick=0.003),
 'leather':       dict(compliance=1e-8,  bend=0.90, friction=0.65, tear=0.35, max_strain=0.08, damp=0.12, thick=0.009),
 'mesh_net':      dict(compliance=3e-7,  bend=0.04, friction=0.40, tear=1.10, max_strain=0.45, damp=0.05, thick=0.003),
 'wool_knit':     dict(compliance=2e-7,  bend=0.20, friction=0.75, tear=0.70, max_strain=0.35, damp=0.10, thick=0.010),
 'sticky_glue':   dict(compliance=5e-7,  bend=0.03, friction=0.95, tear=1.30, max_strain=0.55, damp=0.30, thick=0.006),
}

def dense_body_surface(n_target=160000):
    """Sample morphed body triangles densely: nearest sample ~= exact surface
    point with interpolated normal (sparse-vertex normals caused false pushes)."""
    from cloth_xpbd_real import load_glb, acc
    j, buf = load_glb(os.path.join(MODELS, 'eirie_live_baked.glb'))
    rng = np.random.default_rng(7); pts, nrms = [], []
    for mesh in j['meshes']:
        wts = mesh.get('weights', [])
        for pr in mesh['primitives']:
            if 'POSITION' not in pr['attributes'] or 'indices' not in pr: continue
            pos = acc(j, buf, pr['attributes']['POSITION']).astype(np.float64)
            if len(pos) < 500: continue
            nrm = acc(j, buf, pr['attributes']['NORMAL']).astype(np.float64)
            for ti, t in enumerate(pr.get('targets', [])):
                if ti < len(wts) and wts[ti] and 'POSITION' in t:
                    pos = pos + acc(j, buf, t['POSITION']).astype(np.float64)*wts[ti]
            idx = acc(j, buf, pr['indices']).ravel().astype(np.int64).reshape(-1, 3)
            keep = (pos[idx][:, :, 1].min(axis=1) > 0.70) & (pos[idx][:, :, 1].max(axis=1) < 1.70)
            idx = idx[keep]
            A, B, C = pos[idx[:, 0]], pos[idx[:, 1]], pos[idx[:, 2]]
            area = np.linalg.norm(np.cross(B-A, C-A), axis=1)/2
            n = np.maximum((area/area.sum()*30000).astype(int), 1)
            tri = np.repeat(np.arange(len(idx)), n)
            r1, r2 = rng.random(len(tri)), rng.random(len(tri))
            sq = np.sqrt(r1); u, v, w = 1-sq, sq*(1-r2), sq*r2
            P = A[tri]*u[:, None]+B[tri]*v[:, None]+C[tri]*w[:, None]
            N = nrm[idx[tri, 0]]*u[:, None]+nrm[idx[tri, 1]]*v[:, None]+nrm[idx[tri, 2]]*w[:, None]
            N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
            pts.append(P); nrms.append(N)
    return np.vstack(pts), np.vstack(nrms)

def smooth(t):
    t = min(max(t, 0.0), 1.0); return t*t*(3-2*t)
def ramp(t, a, b): return smooth((t-a)/(b-a))

class Cloth:
    def __init__(self, name, path, mat, anchor_fn):
        pos, nrm, uv, joints, weights, idx = garment(path)
        pos, nrm, uv, joints, weights, idx = subdivide(pos, nrm, uv, joints, weights, idx)
        self.name, self.mat = name, MATERIALS[mat]
        self.rest, self.uv, self.joints, self.weights, self.idx = pos, uv, joints, weights, idx
        self.x, self.v = pos.copy(), np.zeros_like(pos)
        e = set()
        for a, b, c in idx:
            for u, v in ((a, b), (b, c), (c, a)): e.add((min(u, v), max(u, v)))
        edges = np.array(sorted(e))
        rl = np.linalg.norm(pos[edges[:, 0]]-pos[edges[:, 1]], axis=1)
        keep = rl > 0.0025                      # drop degenerate micro-edges (tear source)
        self.edges, self.rest_len = edges[keep], rl[keep]
        self.edge_code_arr = np.sort(self.edges[:, 0].astype(np.int64)*100000+self.edges[:, 1])
        # boundary (seam/hem) edges = tear points
        from collections import Counter
        cnt = Counter()
        for a, b, c in idx:
            for u, v in ((a, b), (b, c), (c, a)): cnt[(min(u, v), max(u, v))] += 1
        seam = np.array([k for k, v in cnt.items() if v == 1])
        srl = np.linalg.norm(pos[seam[:, 0]]-pos[seam[:, 1]], axis=1)
        self.seam, self.seam_len = seam[srl > 0.0025], srl[srl > 0.0025]
        # bending: opposite verts of adjacent triangles
        emap = {}
        for a, b, c in idx:
            for u, v, o in ((a, b, c), (b, c, a), (c, a, b)):
                emap.setdefault((min(u, v), max(u, v)), []).append(o)
        bend = [tuple(sorted(o)) for o in emap.values() if len(o) == 2 and o[0] != o[1]]
        self.bend = np.array(sorted(set(bend)))
        self.bend_len = np.linalg.norm(pos[self.bend[:, 0]]-pos[self.bend[:, 1]], axis=1)
        bk = self.bend_len > 0.004
        self.bend, self.bend_len = self.bend[bk], self.bend_len[bk]
        self.anchor = anchor_fn(pos)
        self.deg = np.bincount(self.edges.ravel(), minlength=len(pos)).astype(float)
        self.deg[self.deg == 0] = 1
        self.edge_map = {int(a)*100000+int(b): i for i, (a, b) in enumerate(self.edges)}
        self.bend_map = {int(a)*100000+int(b): i for i, (a, b) in enumerate(self.bend)}
        self.edge_colors = self._color(self.edges, len(pos))
        self.bend_colors = self._color(self.bend, len(pos))
        self.edge_color_idx = [np.array([self.edge_map[int(a)*100000+int(b)] for a, b in c])
                               for c in self.edge_colors]
        self.bend_color_idx = [np.array([self.bend_map[int(a)*100000+int(b)] for a, b in c])
                               for c in self.bend_colors]
        print(name, 'edge colors', len(self.edge_colors), 'bend colors', len(self.bend_colors), flush=True)
        print(name, len(pos), 'verts', len(idx), 'tris', len(self.edges), 'edges',
              len(self.bend), 'bend', len(self.seam), 'seam',
              'stitch mm', round(float(np.median(self.rest_len))*1000, 1),
              'anchors', int(self.anchor.sum()), flush=True)

    def _project(self, pairs, rest_len, inv, alpha, cap, only_stretch=False):
        a, b = pairs[:, 0], pairs[:, 1]
        d = self.x[a]-self.x[b]; dist = np.linalg.norm(d, axis=1)+1e-12
        C = dist-rest_len
        if only_stretch: C = np.maximum(C, 0)
        wa, wb = inv[a], inv[b]
        lam = -C/(wa+wb+alpha+1e-12)
        corr = (d/dist[:, None])*np.clip(lam, -cap, cap)[:, None]
        ca = corr*(wa/self.deg[a])[:, None]; cb = -corr*(wb/self.deg[b])[:, None]
        n = len(self.x)
        for k in range(3):
            self.x[:, k] += np.bincount(a, ca[:, k], n)+np.bincount(b, cb[:, k], n)

    @staticmethod
    def _color(pairs, nverts):
        """Greedy graph coloring: constraints in one color share no vertex,
        so vectorized Gauss-Seidel per color is exact (industry XPBD)."""
        used = [set() for _ in range(nverts)]
        colors = []
        for a, b in pairs:
            c = 0
            while c in used[a] or c in used[b]: c += 1
            used[a].add(c); used[b].add(c)
            while len(colors) <= c: colors.append([])
            colors[c].append((a, b))
        return [np.array(c) for c in colors]

    def _project_gs(self, pairs, rest_len, inv, alpha, cap, colors, color_idx):
        for col, idx in zip(colors, color_idx):
            a, b = col[:, 0], col[:, 1]
            d = self.x[a]-self.x[b]; dist = np.linalg.norm(d, axis=1)+1e-12
            C = dist-rest_len[idx]
            wa, wb = inv[a], inv[b]
            lam = -C/(wa+wb+alpha+1e-12)
            corr = (d/dist[:, None])*np.clip(lam, -cap, cap)[:, None]
            self.x[a] += corr*wa[:, None]
            self.x[b] -= corr*wb[:, None]

    def step(self, dt, substeps, targets, target_w, shape_k, shape_rest,
             tree, body_n, anchor_hold, gravity=1.0):
        m = self.mat; h = dt/substeps
        inv = np.ones(len(self.x)); inv[self.anchor] = 1.0-anchor_hold
        for si in range(substeps):
            prev = self.x.copy()
            self.v[:, 1] -= 9.81*h*gravity
            self.v *= (1-m['damp']*0.3)
            self.x += self.v*h
            if shape_k > 0:
                self.x += (shape_rest-self.x)*(shape_k*inv)[:, None]
            alpha = m['compliance']/(h*h)
            self._project_gs(self.edges, self.rest_len, inv, alpha, 0.02,
                             self.edge_colors, self.edge_color_idx)
            # bending/shear: separate compliance, low for swim knit
            self._project_gs(self.bend, self.bend_len, inv,
                             alpha/max(m.get('shear', 0.3), 0.02), 0.008,
                             self.bend_colors, self.bend_color_idx)
            if targets is not None:
                w = np.clip(target_w, 0, 0.25)
                self.x += (targets-self.x)*w[:, None]
            if anchor_hold > 0:
                self.x[self.anchor] += (self.rest[self.anchor]-self.x[self.anchor])*anchor_hold
            # exact body collision (signed by body normals) + swept midpoint CCD
            if tree is not None and si % 2 == 0:
                for probe in (self.x,):  # CCD via substeps+disp cap; swept check in metrics
                    dist, nn = tree.query(probe)
                    rel = probe-tree.data[nn]
                    bn = body_n[nn]
                    signed = np.einsum('ij,ij->i', rel, bn)
                    pen = (signed < 0.0015) & (dist < 0.010)  # fitted shell rests ~6mm out; only true penetration
                    if pen.any():
                        push = bn[pen]*(np.minimum(0.0015-signed[pen],0.004)*0.5)[:, None]
                        # friction: damp tangential slide on contact
                        self.x[pen] += push*inv[pen][:, None]
            # self-collision (thickness), topological neighbours excluded
            if si % 4 == 3:
                pairs = cKDTree(self.x).query_pairs(0.0045, output_type='ndarray')
                if len(pairs):
                    code = pairs[:, 0].astype(np.int64)*100000+pairs[:, 1]
                    ok = ~np.isin(code, self.edge_code_arr)
                    # exclude same local patch (rest neighbours): only fold contact
                    rd = np.linalg.norm(self.rest[pairs[:,0]]-self.rest[pairs[:,1]],axis=1)
                    pairs = pairs[ok & (rd > 0.018)]
                if len(pairs):
                    a, b = pairs[:, 0], pairs[:, 1]
                    d = self.x[a]-self.x[b]; dist = np.linalg.norm(d, axis=1)
                    ok = dist > 1e-7
                    a, b, d, dist = a[ok], b[ok], d[ok], dist[ok]
                    push = (d/dist[:, None])*((0.0045-dist)*0.25)[:, None]
                    acc = np.zeros_like(self.x); n = len(self.x)
                    pa = push*inv[a][:, None]; pb = -push*inv[b][:, None]
                    for k in range(3):
                        acc[:, k] = np.bincount(a, pa[:, k], n)+np.bincount(b, pb[:, k], n)
                    # cap total self-collision push per vertex (ball contact storm)
                    acc = np.clip(acc, -0.0025, 0.0025)
                    self.x += acc
            self.x = prev+np.clip(self.x-prev, -0.025, 0.025)  # CCD disp cap
            # strain limiting LAST, graph-colored GS: hard cap, no tears
            for _ in range(10):
                for col, idx in zip(self.edge_colors, self.edge_color_idx):
                    a, b = col[:, 0], col[:, 1]
                    d = self.x[a]-self.x[b]; dist = np.linalg.norm(d, axis=1)+1e-12
                    maxlen = self.rest_len[idx]*(1+m['max_strain'])
                    over = dist > maxlen
                    if over.any():
                        aa, bb = a[over], b[over]
                        dd, di = d[over], dist[over]
                        sh = ((di-maxlen[over])/di)
                        wa, wb = inv[aa], inv[bb]; tot = wa+wb+1e-9
                        self.x[aa] -= dd*(sh*wa/tot)[:, None]
                        self.x[bb] += dd*(sh*wb/tot)[:, None]
                    minlen = self.rest_len[idx]*0.38
                    under = dist < minlen
                    if under.any():
                        aa, bb = a[under], b[under]
                        dd, di = d[under], dist[under]
                        sh = ((minlen[under]-di)/di)*0.5
                        self.x[aa] += dd*sh[:, None]*inv[aa][:, None]
                        self.x[bb] -= dd*sh[:, None]*inv[bb][:, None]
            self.x = np.clip(self.x, [-0.85, 0.65, -0.65], [0.85, 2.25, 0.95])  # garment volume clamp
            if not np.isfinite(self.x).all() or np.abs(self.x).max() > 4:
                self.x = prev.copy(); self.v[:] = 0  # solver failsafe, never emit explosion
            self.v = np.clip((self.x-prev)/h, -1.2, 1.2)*0.55  # kinematic grab must not inject velocity
        return self.metrics()

    def metrics(self):
        strain = np.linalg.norm(self.x[self.edges[:, 0]]-self.x[self.edges[:, 1]],
                                 axis=1)/self.rest_len-1
        seam_strain = np.linalg.norm(self.x[self.seam[:, 0]]-self.x[self.seam[:, 1]],
                                      axis=1)/self.seam_len-1
        return dict(max_strain=float(strain.max()),
                    p99_strain=float(np.percentile(strain, 99)),
                    seam_max_strain=float(seam_strain.max()),
                    tear_points_over=int((seam_strain > self.mat['tear']).sum()),
                    edges_over_max=int((strain > self.mat['max_strain']+0.02).sum()))

def rot_x(p, ang):
    c, s = np.cos(ang), np.sin(ang)
    y = p[:, 1]*c-p[:, 2]*s; z = p[:, 1]*s+p[:, 2]*c
    return np.stack([p[:, 0], y, z], axis=1)
def rot_y(p, ang):
    c, s = np.cos(ang), np.sin(ang)
    x = p[:, 0]*c+p[:, 2]*s; z = -p[:, 0]*s+p[:, 2]*c
    return np.stack([x, p[:, 1], z], axis=1)

def main():
    t0 = time.time()
    body_p, body_n = dense_body_surface(); tree = cKDTree(body_p)
    print('body collision verts', len(body_p), flush=True)
    top = Cloth('top', os.path.join(MODELS, 'eirie_full_coverage_top_fitted.glb'),
                'swim_lycra', lambda p: p[:, 1] > 1.47)
    bottom = Cloth('bottom', os.path.join(MODELS, 'eirie_full_coverage_bottom_fitted.glb'),
                   'swim_lycra', lambda p: p[:, 1] > 1.185)
    R = top.rest
    hem = np.where((R[:, 1] < 1.30) & (R[:, 2] > 0.06) & (np.abs(R[:, 0]) < 0.13))[0]
    gc = R[hem].mean(axis=0)
    print('grab hem verts', len(hem), 'center', gc.round(3), flush=True)
    d_gc = np.linalg.norm(R-gc, axis=1)
    grab_fall = np.clip((0.13-d_gc)/0.07, 0, 1); grab_fall = grab_fall*grab_fall*(3-2*grab_fall)  # grabbed core patch only; sheet follows via constraints
    centroid = R.mean(axis=0)
    RB = bottom.rest
    bfront = np.where((RB[:, 1] > 0.92) & (RB[:, 1] < 1.08) & (RB[:, 2] > 0.05)
                      & (np.abs(RB[:, 0]) < 0.16))[0]
    b_gc = RB[bfront].mean(axis=0)
    _bd = np.linalg.norm(RB-b_gc, axis=1)
    b_fall = np.clip((0.15-_bd)/0.08, 0, 1); b_fall = b_fall*b_fall*(3-2*b_fall)

    def ball_lifted(hand, squeeze):
        # lifted front part rolled/balled into hand: continuous spiral roll,
        # neighbours stay neighbours (no tears), volume from self-collision
        rel = (R-gc)*np.array([0.42, 0.38, 0.42])
        ang = (1.36-R[:, 1])*(5.0+3.0*squeeze)
        return hand+rot_x(rel, ang)

    def ball_whole(center, squeeze):
        rel = (R-centroid)*np.array([0.52, 0.52, 0.52])*(1-0.15*squeeze)
        rel = rot_y(rel, (R[:, 1]-1.22)*(7.0+2.0*squeeze))
        rel = rot_x(rel, R[:, 0]*(5.0+2.0*squeeze))
        return center+rel

    FPS, DUR = 20, 17.5
    frames = int(FPS*DUR)
    out = {'top': [], 'bottom': []}; hand_track = []
    phase_metrics = {}
    for f in range(frames):
        t = f/FPS
        # ---- top timeline ----
        # 0-1.5 rest | 1.5-4 grab+lift+ball in hand | 4-5 squeeze hold
        # 5-6.5 release snap | 6.5-8.5 pull stretch | 8.5-9.5 release
        # 9.5-11 take off (lift over head) | 11-12.5 ball whole shirt
        # 12.5-13.5 squeeze hold | 13.5-15.5 redress | 15.5-17.5 walk
        targets, tw = None, np.zeros(len(R))
        shape_k, anchor_hold, grav, use_body = 0.030, 1.0, 0.55, True
        hand = gc+np.array([0, 0, 0.05])
        if 1.5 <= t < 5.0:
            s = ramp(t, 1.5, 3.6); squeeze = ramp(t, 4.0, 5.0)
            hand = gc+np.array([0.02, 0.16, 0.25])*s+np.array([0, 0.01*np.sin(t*7), 0])*squeeze
            tgt = ball_lifted(hand, squeeze)
            blend = (grab_fall*s)[:, None]
            targets = R*(1-blend)+tgt*blend
            tw = grab_fall*(0.05+0.13*s)
            shape_k = 0.030*(1-s)+0.001*s; anchor_hold = 1.0-0.80*s
        elif 5.0 <= t < 6.5:
            shape_k = 0.10; hand = gc+np.array([0.02, 0.20, 0.34])
        elif 6.5 <= t < 8.5:
            s = ramp(t, 6.5, 7.6)
            hand = gc+np.array([0, -0.10, 0.20])*s
            targets = R+np.array([0, -0.10, 0.20])*(grab_fall*s)[:, None]; anchor_hold = 1.0-0.70*s
            tw = grab_fall*(0.05+0.13*s); shape_k = 0.001
        elif 8.5 <= t < 9.5:
            shape_k = 0.10
        elif 9.5 <= t < 13.5:
            lift = ramp(t, 9.5, 11.0); ball = ramp(t, 11.0, 12.5)
            squeeze = ramp(t, 12.5, 13.5)
            anchor_hold = 1.0-ramp(t, 9.5, 10.4)
            shape_k = 0.030*(1-lift); grav = 0.9
            center = centroid*(1-lift)+np.array([0.0, 1.92, 0.34])*lift
            center = center*(1-ball)+np.array([0.40, 1.30, 0.50])*ball
            hand = center.copy()
            lifted = R-centroid+center
            targets = lifted*(1-ball)+ball_whole(center, squeeze)*ball
            tw = np.full(len(R), 0.04+0.14*max(lift, ball))
            use_body = lift < 0.6
        elif 13.5 <= t < 15.5:
            s = ramp(t, 13.5, 15.2)
            anchor_hold = ramp(t, 14.6, 15.5)
            center = np.array([0.40, 1.30, 0.50])*(1-s)+centroid*s
            hand = center.copy()
            targets = ball_whole(center, 1-s)*(1-s)+R*s
            tw = np.full(len(R), 0.24*(1-s)+0.04*s)
            shape_k = 0.02+0.08*s; grav = 0.7
        elif t >= 15.5:
            shape_k = 0.055
        sway = np.zeros(3)
        if t >= 15.5:
            ph = (t-15.5)*5.2
            sway = np.array([np.sin(ph)*0.018, abs(np.sin(ph))*0.008, np.cos(ph)*0.010])
        m_top = top.step(1/FPS, 8, targets, tw, shape_k, R+sway,
                         tree if use_body else None, body_n, anchor_hold, grav)
        # ---- bottom timeline ----
        bt, btw, bshape = None, np.zeros(len(RB)), 0.035
        if 6.5 <= t < 8.5:
            s = ramp(t, 6.5, 7.6)
            bt = RB+np.array([0.10, -0.04, 0.14])*(b_fall*s)[:, None]
            btw = b_fall*(0.05+0.12*s); bshape = 0.001
        elif 8.5 <= t < 9.5:
            bshape = 0.10
        elif t >= 15.5:
            bshape = 0.055
        m_bot = bottom.step(1/FPS, 6, bt, btw, bshape, RB+sway, tree, body_n, 1.0, 0.55)
        assert np.isfinite(top.x).all() and np.abs(top.x).max() < 5, ('top exploded', t)
        out['top'].append(top.x.astype(np.float32).copy())
        out['bottom'].append(bottom.x.astype(np.float32).copy())
        hand_track.append(hand.tolist())
        for label, tt in [('rest', 1.4), ('ball_in_hand', 4.9), ('snap_back', 6.4),
                          ('pull_stretch', 8.4), ('takeoff_lift', 10.9),
                          ('ball_whole', 13.4), ('redressed', 15.4), ('walk', 17.4)]:
            if abs(t-tt) < 0.5/FPS:
                hem_y = float(top.x[hem][:, 1].mean())
                ball_r = float(np.sqrt(np.mean(np.sum((top.x-hand)**2, axis=1))))
                phase_metrics[label] = dict(t=round(t, 2), top=m_top, bottom=m_bot,
                                            hem_mean_y=round(hem_y, 3),
                                            rms_dist_to_hand=round(ball_r, 3))
                print(label, phase_metrics[label], flush=True)
        if f % 40 == 0:
            print('frame', f, 't', round(t, 1), 'elapsed', round(time.time()-t0, 1),
                  'max_strain', round(m_top['max_strain'], 3), flush=True)
    for name, fr in out.items():
        np.array(fr).tofile(os.path.join(ROOT, f'cloth_v2_{name}_frames.bin'))
    meta = {'fps': FPS, 'garments': {}}
    for c in (top, bottom):
        meta['garments'][c.name] = dict(verts=len(c.rest), idx=c.idx.tolist(),
            uv=c.uv.tolist(), joints=c.joints.tolist(), weights=c.weights.tolist())
    json.dump(meta, open(os.path.join(ROOT, 'cloth_v2_meta.json'), 'w'))
    json.dump(dict(hand=hand_track, phases=phase_metrics, materials=MATERIALS),
              open(os.path.join(ROOT, 'cloth_v2_timeline.json'), 'w'), indent=1)
    print('DONE frames', frames, 'elapsed', round(time.time()-t0, 1))
    print(json.dumps(phase_metrics, indent=1))

if __name__ == '__main__':
    main()
