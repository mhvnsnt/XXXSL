import bpy, sys, json
from collections import defaultdict

argv = sys.argv[sys.argv.index("--") + 1:]
out_path = argv[0]

def components_at(me, decimals):
    canon = {}
    cid = []
    for v in me.vertices:
        key = (round(v.co.x, decimals), round(v.co.y, decimals), round(v.co.z, decimals))
        if key not in canon:
            canon[key] = len(canon)
        cid.append(canon[key])
    parent = list(range(len(canon)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb: parent[ra] = rb
    for e in me.edges:
        union(cid[e.vertices[0]], cid[e.vertices[1]])
    sizes = defaultdict(int)
    for i in canon.values():
        sizes[find(i)] += 1
    return sorted(sizes.values(), reverse=True)

report = {}
for suffix in ("", ".002"):
    name = "Skin_Body__Mt_Skin" + suffix
    ob = bpy.data.objects.get(name)
    me = ob.data
    entry = {"verts": len(me.vertices), "polys": len(me.polygons), "edges": len(me.edges)}
    for dec in (4, 3, 2):
        sizes = components_at(me, dec)
        entry[f"components_at_1e-{dec}"] = {"count": len(sizes), "largest": sizes[:6]}
    report[name] = entry

with open(out_path, "w") as f:
    json.dump(report, f, indent=1)
print("PARTS3 DONE", out_path)
