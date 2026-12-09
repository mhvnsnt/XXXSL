import json, gzip, numpy as np, os
d = np.load(os.path.expanduser("~/workspace/xxxsl-wiring/work/trio_basis/Base female.npz"), allow_pickle=True)
co = d['co'].astype(np.float64); polys = d['polys']
base = co[:16556]
edges = set()
for p in polys:
    p=list(p)
    for i in range(len(p)):
        a,b = p[i], p[(i+1)%len(p)]
        if a<16556 and b<16556: edges.add((min(a,b),max(a,b)))
edges = np.array(sorted(edges))
def load_deltas(p):
    raw=open(p,'rb').read()
    if raw[:2]==b'\x1f\x8b': raw=gzip.decompress(raw)
    dd=json.loads(raw); ma=dd['modifier_library'][0]; mc=ma.get('morph')
    if isinstance(mc,str): mc=json.loads(mc)
    vals=mc['deltas']['values']
    return np.array([v[0] for v in vals]), np.array([[v[1],v[2],v[3]] for v in vals],dtype=np.float64)
from scipy.spatial import cKDTree
tree = cKDTree(np.column_stack([-base[:,0], base[:,1], base[:,2]]))
_, mirror = tree.query(base)
for name, path in [("Arzu Body","~/workspace/xxxsl-acquisition/arzu/Arzu G8F/Arzu For Genesis 8 Female/data/DAZ 3D/Genesis 8/Female/Morphs/GordoElcorado/Arzu/Arzu Body.dsf"),
                   ("Gymbo Fantasy FBB","~/workspace/xxxsl-acquisition/gymbo-fantasy-fbb/Fantasy Female Bodybuilder Morph/data/Daz 3D/Genesis 8/Female/Morphs/Gymbo/Fantasy Female Bodybuilder Morph.dsf"),
                   ("Gymbo Female BB","~/workspace/xxxsl-acquisition/gymbo-female-bodybuilder/Female Bodybuilder Body Morph/data/Daz 3D/Genesis 8/Female/Morphs/Gymbo/Female Bodybuilder Morph.dsf")]:
    idx, delta = load_deltas(os.path.expanduser(path))
    full = np.zeros((16556,3)); full[idx] = delta
    mir = full[mirror].copy(); mir[:,0] *= -1
    num = np.linalg.norm(full-mir,axis=1).mean(); den = np.linalg.norm(full,axis=1).mean()
    # spike test at DAZ cm->m scale
    new = base + full*0.01
    e0 = np.linalg.norm(base[edges[:,0]]-base[edges[:,1]],axis=1)
    e1 = np.linalg.norm(new[edges[:,0]]-new[edges[:,1]],axis=1)
    ratio = e1/np.maximum(e0,1e-9)
    print(f"{name}: mirror-mismatch {num:.4f} vs mean|delta| {den:.4f} (symmetry score {1-num/max(den,1e-9):.2f}) | edge stretch p50 {np.percentile(ratio,50):.3f} p99 {np.percentile(ratio,99):.3f} max {ratio.max():.2f}")
    # waist/chest circumference change via cross-section hull approx: use x-extent at z bands
    for zc,label in [(1.02,'waist'),(1.32,'chest'),(0.95,'hip')]:
        band = np.abs(base[:,2]-zc)<0.02
        bandn = np.abs(new[:,2]-zc)<0.02
        if band.sum()>10:
            print(f"   {label}: x-extent {base[band,0].max()-base[band,0].min():.3f} -> {new[bandn,0].max()-new[bandn,0].min():.3f} m; y-extent {base[band,1].max()-base[band,1].min():.3f} -> {new[bandn,1].max()-new[bandn,1].min():.3f} m")
