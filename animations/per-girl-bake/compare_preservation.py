#!/usr/bin/env python3
"""Preservation compare for a per-girl bake: original GLB vs baked GLB.
Checks (spec §5): bone names + parent map identical, mesh count,
per-mesh vertex counts, per-mesh morph-target counts identical.
Prints PASS/FAIL lines; exit code = number of failures."""
import json, struct, sys

def load(p):
    d = open(p, 'rb').read()
    assert d[:4] == b'glTF', p
    ln = struct.unpack('<I', d[12:16])[0]
    return json.loads(d[20:20 + ln])

def profile(g):
    nodes = g.get('nodes', [])
    parent = {}
    for i, n in enumerate(nodes):
        for c in n.get('children', []):
            parent[c] = i
    bones = {}
    for s in g.get('skins', []):
        for j in s['joints']:
            nm = nodes[j].get('name', '?')
            pj = parent.get(j)
            bones[nm] = nodes[pj].get('name', '?') if pj is not None else None
    meshes = []
    for m in g.get('meshes', []):
        prims = m.get('primitives', [])
        verts = 0
        morphs = 0
        for pr in prims:
            acc = g['accessors'][pr['attributes']['POSITION']]
            verts += acc['count']
            morphs = max(morphs, len(pr.get('targets', [])))
        meshes.append({'name': m.get('name', '?'), 'verts': verts,
                       'morphs': morphs, 'prims': len(prims)})
    return bones, meshes

fails = 0
def check(label, ok, detail=""):
    global fails
    print(("PASS " if ok else "FAIL ") + label + ((" | " + detail) if detail else ""))
    if not ok:
        fails += 1

a = load(sys.argv[1]); b = load(sys.argv[2])
ba, ma = profile(a); bb, mb = profile(b)
check("bone count identical", len(ba) == len(bb), f"{len(ba)} vs {len(bb)}")
check("bone name set identical", set(ba) == set(bb),
      f"only-orig={sorted(set(ba)-set(bb))[:5]} only-baked={sorted(set(bb)-set(ba))[:5]}")
diff_parents = [n for n in ba if n in bb and ba[n] != bb[n]]
check("bone parents identical", not diff_parents, f"diffs={diff_parents[:5]}")
check("mesh count identical", len(ma) == len(mb), f"{len(ma)} vs {len(mb)}")
mb_by_name = {m['name']: m for m in mb}
for m in ma:
    o = mb_by_name.get(m['name'])
    check(f"mesh {m['name']}: vertex count", o is not None and o['verts'] == m['verts'],
          f"{m['verts']} vs {o['verts'] if o else 'MISSING'}")
    check(f"mesh {m['name']}: morph-target count", o is not None and o['morphs'] == m['morphs'],
          f"{m['morphs']} vs {o['morphs'] if o else 'MISSING'}")
print("PRESERVATION DONE failures=", fails)
sys.exit(fails)
