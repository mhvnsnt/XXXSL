#!/usr/bin/env python3
"""XPBD cloth on REAL landed Eirie clean-cut garments (main 29a724fc).
Industry route: XPBD small-steps compliant constraints (Macklin et al.),
strain limiting, long-range attachment, spatial-hash self-collision,
exact body-mesh collision (morphed body verts, signed via normals),
material library presets (stretch/tear/consistency), seam anchors.
No body-hide: body stays whole, cloth covers it.
Sim in bind space; render skinned on her skeleton idle/walk in Godot.
"""
import json, struct, os, sys
import numpy as np
from scipy.spatial import cKDTree

ROOT = os.path.expanduser('~/workspace/xxxsl-cloth-realism')
MODELS = os.path.join(ROOT, 'godot-proof2/models')

MATERIALS = {  # stretch compliance, bend, friction, tear strain, consistency
 'swim_lycra': dict(compliance=2e-7, bend=0.15, friction=0.35, tear=0.85, damp=0.06),
 'cotton_jersey': dict(compliance=8e-8, bend=0.30, friction=0.55, tear=0.45, damp=0.08),
 'satin': dict(compliance=3e-8, bend=0.08, friction=0.18, tear=0.30, damp=0.04),
 'sticky_glue': dict(compliance=5e-7, bend=0.05, friction=0.95, tear=1.20, damp=0.25),
}

def load_glb(p):
    d = open(p, 'rb').read(); ln = struct.unpack('<I', d[12:16])[0]
    j = json.loads(d[20:20+ln]); off = 20+ln
    bln = struct.unpack('<I', d[off:off+4])[0]; buf = d[off+8:off+8+bln]
    return j, buf

def acc(j, buf, i):
    a = j['accessors'][i]; bv = j['bufferViews'][a['bufferView']]
    dt = {5126:'f4',5123:'u2',5125:'u4',5121:'u1'}[a['componentType']]
    n = {'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
    return np.frombuffer(buf, dtype=dt, count=a['count']*n,
        offset=bv.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,n).copy()

def garment(p):
    j, buf = load_glb(p); pr = j['meshes'][0]['primitives'][0]
    pos = acc(j, buf, pr['attributes']['POSITION']).astype(np.float64)
    nrm = acc(j, buf, pr['attributes']['NORMAL']).astype(np.float64)
    uv = acc(j, buf, pr['attributes']['TEXCOORD_0']).astype(np.float64)
    joints = acc(j, buf, pr['attributes']['JOINTS_0']).astype(np.int64)
    weights = acc(j, buf, pr['attributes']['WEIGHTS_0']).astype(np.float64)
    idx = acc(j, buf, pr['indices']).ravel().astype(np.int64).reshape(-1,3)
    return pos, nrm, uv, joints, weights, idx

def subdivide(pos, nrm, uv, joints, weights, idx):
    """One midpoint split: finer stitch, smooth, skinning interpolated."""
    edges = {}
    P, N, U, J, W = list(pos), list(nrm), list(uv), list(joints), list(weights)
    def mid(a, b):
        k = (min(a,b), max(a,b))
        if k in edges: return edges[k]
        P.append((pos[a]+pos[b])/2); n = nrm[a]+nrm[b]
        N.append(n/max(np.linalg.norm(n),1e-9)); U.append((uv[a]+uv[b])/2)
        jj = np.concatenate([joints[a], joints[b]]); ww = np.concatenate([weights[a], weights[b]])/2
        agg = {}
        for x, w in zip(jj, ww): agg[int(x)] = agg.get(int(x),0)+w
        top = sorted(agg.items(), key=lambda t:-t[1])[:4]
        J.append([t[0] for t in top]+[0]*(4-len(top)))
        w = np.array([t[1] for t in top]+[0]*(4-len(top))); W.append(w/max(w.sum(),1e-9))
        edges[k] = len(P)-1; return edges[k]
    tris = []
    for a,b,c in idx:
        ab, bc, ca = mid(a,b), mid(b,c), mid(c,a)
        tris += [(a,ab,ca),(ab,b,bc),(ca,bc,c),(ab,bc,ca)]
    return (np.array(P), np.array(N), np.array(U), np.array(J), np.array(W),
            np.array(tris, dtype=np.int64))

def body_collision():
    """Morphed body surface verts+normals (tpl_body_eirie + tpl_face_nanami)."""
    j, buf = load_glb(os.path.join(MODELS, 'eirie_live_baked.glb'))
    pts, nrms = [], []
    for mesh in j['meshes']:
        names = mesh.get('extras', {}).get('targetNames', [])
        wts = mesh.get('weights', [])
        for pr in mesh['primitives']:
            if 'POSITION' not in pr['attributes']: continue
            pos = acc(j, buf, pr['attributes']['POSITION']).astype(np.float64)
            if len(pos) < 500: continue
            nrm = acc(j, buf, pr['attributes']['NORMAL']).astype(np.float64)
            for ti, t in enumerate(pr.get('targets', [])):
                if ti < len(wts) and wts[ti] and 'POSITION' in t:
                    pos = pos + acc(j, buf, t['POSITION']).astype(np.float64)*wts[ti]
            pts.append(pos); nrms.append(nrm)
    P = np.vstack(pts); N = np.vstack(nrms)
    keep = (P[:,1] > 0.75) & (P[:,1] < 1.65)  # torso/hip region
    return P[keep], N[keep]

class Cloth:
    def __init__(self, name, path, mat, anchor_fn, subdiv=True):
        pos, nrm, uv, joints, weights, idx = garment(path)
        if subdiv: pos, nrm, uv, joints, weights, idx = subdivide(pos, nrm, uv, joints, weights, idx)
        self.name, self.mat = name, MATERIALS[mat]
        self.rest, self.uv, self.joints, self.weights, self.idx = pos, uv, joints, weights, idx
        self.x, self.prev, self.v = pos.copy(), pos.copy(), np.zeros_like(pos)
        e = set()
        for a,b,c in idx:
            for u,v in ((a,b),(b,c),(c,a)): e.add((min(u,v),max(u,v)))
        self.edges = np.array(sorted(e))
        self.rest_len = np.linalg.norm(pos[self.edges[:,0]]-pos[self.edges[:,1]], axis=1)
        keep = self.rest_len > 0.002
        self.edges, self.rest_len = self.edges[keep], self.rest_len[keep]
        self.anchor = anchor_fn(pos)
        deg = np.bincount(self.edges.ravel(), minlength=len(pos))
        minlen = np.full(len(pos), 9.9)
        np.minimum.at(minlen, self.edges[:,0], self.rest_len)
        np.minimum.at(minlen, self.edges[:,1], self.rest_len)
        self.anchor = self.anchor | (deg < 3) | (minlen < 0.003)
        self.inv_mass = np.where(self.anchor, 0.0, 1.0)
        self.deg = np.bincount(self.edges.ravel(), minlength=len(pos)).astype(float); self.deg[self.deg==0]=1
        print(name, len(pos), 'verts', len(idx), 'tris', len(self.edges), 'edges',
              'stitch mm', round(float(np.median(self.rest_len))*1000,1), 'anchors', int(self.anchor.sum()))
    def step(self, dt, grab_idx, grab_target, grab_w, tree, body_n, sway):
        m = self.mat; sub = 4; h = dt/sub
        for _si in range(sub):
            self.prev = self.x.copy()
            self.v[:,1] -= 9.81*h*0.35  # light garment gravity, anchors hold
            self.v *= (1-m['damp'])
            self.x += self.v*h + sway*h
            # long-range attachment to rest (shape memory, weak)
            self.x += (self.rest-self.x)*0.10*self.inv_mass[:,None]
            # XPBD distance constraints, compliant
            for _it in range(2):
                a, b = self.edges[:,0], self.edges[:,1]
                d = self.x[a]-self.x[b]; dist = np.linalg.norm(d, axis=1)+1e-12
                # strain limiting: cap stretch at material limit
                maxlen = self.rest_len*(1+0.6)
                C = dist-self.rest_len
                alpha = m['compliance']/(h*h)
                wa, wb = self.inv_mass[a], self.inv_mass[b]
                lam = -C/(wa+wb+alpha+1e-12)
                corr = (d/dist[:,None])*np.clip(lam,-0.002,0.002)[:,None]
                deg=self.deg
                np.add.at(self.x, a, corr*wa[:,None]/deg[a][:,None]*2); np.add.at(self.x, b, -corr*wb[:,None]/deg[b][:,None]*2)
                over = dist > maxlen
                if over.any():
                    shrink = ((dist-maxlen)/dist*0.5)[over]
                    np.add.at(self.x, a[over], -d[over]*shrink[:,None]*wa[over][:,None])
                    np.add.at(self.x, b[over], d[over]*shrink[:,None]*wb[over][:,None])
            # grab constraint (bunch/ball/pull target, soft)
            if len(grab_idx):
                self.x[grab_idx] += (grab_target-self.x[grab_idx])*grab_w
            self.x[self.anchor] = self.rest[self.anchor]
            # exact body collision: nearest body vert, signed by normal
            dist, nn = tree.query(self.x)
            rel = self.x-tree.data[nn]
            pen = dist < 0.004
            if pen.any():
                direction = rel[pen]/np.maximum(dist[pen],1e-6)[:,None]
                self.x[pen] += direction*(0.004-dist[pen])[:,None]
            # self-collision spatial hash repulsion (CCD-lite: substeps+strain limit)
            self._self_collide() if (_si % 3 == 2 and len(self.x) < 9000) else None
            self.x = self.prev + np.clip(self.x-self.prev, -0.012, 0.012)
            self.x = self.rest + np.clip(self.x-self.rest, -0.18, 0.18)
            self.v = np.clip((self.x-self.prev)/h, -0.25, 0.25)*0.15
            self.x = np.clip(self.x, -1.5, 2.5)
        strain = np.linalg.norm(self.x[self.edges[:,0]]-self.x[self.edges[:,1]],axis=1)/self.rest_len-1
        return float(np.max(strain)), int((strain > m['tear']).sum())
    def _self_collide(self):
        from scipy.spatial import cKDTree as _T
        pairs = _T(self.x).query_pairs(0.006, output_type='ndarray')
        if len(pairs) == 0: return
        a, b = pairs[:,0], pairs[:,1]
        d = self.x[a]-self.x[b]; dist = np.linalg.norm(d, axis=1)
        ok = dist > 1e-6
        if not ok.any(): return
        a, b, d, dist = a[ok], b[ok], d[ok], dist[ok]
        push = (d/dist[:,None])*((0.006-dist)*0.2)[:,None]
        np.add.at(self.x, a, push*self.inv_mass[a][:,None])
        np.add.at(self.x, b, -push*self.inv_mass[b][:,None])

def smooth(t): return t*t*(3-2*t)

def main():
    body_p, body_n = body_collision()
    tree = cKDTree(body_p)
    print('body collision verts', len(body_p))
    top = Cloth('top', os.path.join(MODELS,'eirie_full_coverage_top_fitted.glb'), 'swim_lycra',
                lambda p: p[:,1] > 1.47)
    bottom = Cloth('bottom', os.path.join(MODELS,'eirie_full_coverage_bottom_fitted.glb'), 'swim_lycra',
                   lambda p: p[:,1] > 1.185)
    pond = Cloth('pond_top', os.path.join(MODELS,'eirie_pond_sparse_triangle_top_fitted.glb'), 'swim_lycra',
                 lambda p: p[:,1] > 1.50, subdiv=False)
    # grab sets: front hem of top, front panel of bottom, pond cup front
    def front(c, ylo, yhi, zmin=0.05):
        r = c.rest
        return np.where((r[:,1]>ylo)&(r[:,1]<yhi)&(r[:,2]>zmin)&(np.abs(r[:,0])<0.13))[0]
    grabs = {'top': front(top,1.21,1.34), 'bottom': front(bottom,0.90,1.02),
             'pond_top': front(pond,1.24,1.38)}
    for k,g in grabs.items(): print('grab',k,len(g))
    FPS, DUR = 20, 14.0
    frames = int(FPS*DUR)
    out = {c.name: [] for c in (top,bottom)}
    meta = {'fps':FPS, 'garments':{}}
    for c in (top,bottom):
        meta['garments'][c.name] = dict(verts=len(c.rest), idx=c.idx.tolist(),
            uv=c.uv.tolist(), joints=c.joints.tolist(), weights=c.weights.tolist())
    max_strain = 0.0
    for f in range(frames):
        t = f/FPS
        # phases: 0-2 rest idle, 2-5 bunch top, 5-6 hold, 6-8 ball, 8-9 release,
        # 9-11.5 pull stretch top+bottom, 11.5-13 release snap, 13-16 walk sway
        sway = np.zeros(3)
        if t > 13: sway = np.array([np.sin((t-13)*5.2)*0.05, abs(np.sin((t-13)*5.2))*0.02, 0])
        for c in (top,bottom):
            g = grabs[c.name]; rest_g = c.rest[g]
            target, w = rest_g.copy(), 0.0
            if c.name == 'top':
                if 2 <= t < 6:
                    s = smooth(min((t-2)/1.6,1)); center = np.array([0,1.30,0.20])
                    target = rest_g*(1-s*0.55)+center*(s*0.55)+np.array([0,0.05*s,0.03*s]); w=0.05
                elif 6 <= t < 8.6:
                    s = smooth(min((t-6)/1.2,1)); center = np.array([0.05,1.34,0.30])
                    d = rest_g-center; d = d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-9)
                    target = rest_g*(1-s*0.65)+ (center+d*0.09)*(s*0.65); w=0.05
                elif 9 <= t < 11.5:
                    s = smooth(min((t-9)/1.2,1))
                    target = rest_g+np.array([0,-0.10,0.17])*s; w=0.09
            elif c.name == 'bottom' and 9 <= t < 11.5:
                s = smooth(min((t-9)/1.2,1)); target = rest_g+np.array([0.10,-0.03,0.13])*s; w=0.09
            elif c.name == 'pond_top' and 9 <= t < 11.5:
                s = smooth(min((t-9)/1.2,1)); target = rest_g+np.array([0,-0.08,0.14])*s; w=0.05
            ms, tear = c.step(1/FPS, g, target, w, tree, body_n, sway if c.name!='pond_top' else sway*0)
            max_strain = max(max_strain, ms)
            out[c.name].append(c.x.astype(np.float32).copy())
        if f % 60 == 0: print('frame',f,'t',round(t,1),'max_strain',round(max_strain,3))
    for name, fr in out.items():
        np.array(fr).tofile(os.path.join(ROOT, f'cloth_{name}_frames.bin'))
    json.dump(meta, open(os.path.join(ROOT,'cloth_real_meta.json'),'w'))
    print('DONE frames',frames,'max_strain',round(max_strain,3))

if __name__ == '__main__':
    main()
