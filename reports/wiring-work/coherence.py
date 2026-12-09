import json, gzip, numpy as np, os
W = os.path.expanduser("~/workspace/xxxsl-wiring/work/trio_basis/Base female.npz")
d = np.load(W, allow_pickle=True)
co = d['co'].astype(np.float64); polys = d['polys']
print("verts:", co.shape, "polys:", len(polys))
# edge set
edges = set()
for p in polys:
    p = list(p)
    for i in range(len(p)):
        a, b = p[i], p[(i+1) % len(p)]
        edges.add((min(a,b), max(a,b)))
edges = np.array(sorted(edges))
cross = ((edges[:,0] < 16556) & (edges[:,1] >= 16556)).sum()
print(f"edges total {len(edges)}, edges crossing vert 16556 boundary: {cross}")
hi = co[16556:]
print("verts 16556+ bbox min", hi.min(0).round(2), "max", hi.max(0).round(2), "| full body bbox min", co.min(0).round(2), "max", co.max(0).round(2))
def load_deltas(p):
    raw = open(p,'rb').read()
    if raw[:2]==b'\x1f\x8b': raw = gzip.decompress(raw)
    dd = json.loads(raw); ma = dd['modifier_library'][0]; mc = ma.get('morph')
    if isinstance(mc,str): mc = json.loads(mc)
    vals = mc['deltas']['values']
    idx = np.array([v[0] for v in vals]); delta = np.array([[v[1],v[2],v[3]] for v in vals], dtype=np.float64)
    return idx, delta
def coherence(idx, delta, edges, seed=None):
    full = np.zeros((16556,3))
    if seed is not None:
        rng = np.random.default_rng(seed); perm = rng.permutation(16556)
        full[perm[idx]] = delta
    else:
        full[idx] = delta
    e = edges[(edges[:,0] < 16556) & (edges[:,1] < 16556)]
    grad = np.linalg.norm(full[e[:,0]] - full[e[:,1]], axis=1).mean()
    mag = np.linalg.norm(full, axis=1).mean()
    return grad, mag, grad/max(mag,1e-9)
for name, path in [("Arzu Body", "~/workspace/xxxsl-acquisition/arzu/Arzu G8F/Arzu For Genesis 8 Female/data/DAZ 3D/Genesis 8/Female/Morphs/GordoElcorado/Arzu/Arzu Body.dsf"),
                   ("Gymbo Fantasy FBB", "~/workspace/xxxsl-acquisition/gymbo-fantasy-fbb/Fantasy Female Bodybuilder Morph/data/Daz 3D/Genesis 8/Female/Morphs/Gymbo/Fantasy Female Bodybuilder Morph.dsf")]:
    idx, delta = load_deltas(os.path.expanduser(path))
    g, m, r = coherence(idx, delta, edges)
    gs, ms, rs = coherence(idx, delta, edges, seed=42)
    print(f"{name}: deltas {len(idx)} maxidx {idx.max()} | REAL grad {g:.4f} mag {m:.4f} ratio {r:.3f} || SHUFFLED grad {gs:.4f} ratio {rs:.3f}")

print("\n--- regional test: head morphs must displace only head-zone verts ---")
for name, path in [("Arzu Head", "~/workspace/xxxsl-acquisition/arzu/Arzu G8F/Arzu For Genesis 8 Female/data/DAZ 3D/Genesis 8/Female/Morphs/GordoElcorado/Arzu/Arzu Head.dsf"),
                   ("Nanami Head", "~/workspace/xxxsl-acquisition/nanami/Nanami G8F/Nanami For Genesis 8 Female/data/DAZ 3D/Genesis 8/Female/Morphs/Voyage/Nanami/Nanami Head.dsf"),
                   ("Meena ThighBendL JCM", "~/workspace/xxxsl-acquisition/meena/data/Daz 3D/Genesis 8/Female/Morphs/ZaapZone/Meena/MeenaThighBendLJCM.dsf")]:
    idx, delta = load_deltas(os.path.expanduser(path))
    mag = np.linalg.norm(delta, axis=1)
    act = idx[mag > 0.01 * mag.max()] if mag.max() > 0 else idx[:0]
    if len(act) == 0: print(name, "no significant deltas"); continue
    z = co[act, 2]
    print(f"{name}: {len(idx)} deltas, {len(act)} significant; z range of displaced verts {z.min():.2f}..{z.max():.2f}; frac above z=1.45: {(z>1.45).mean():.2f}; frac below z=1.1: {(z<1.1).mean():.2f}")
