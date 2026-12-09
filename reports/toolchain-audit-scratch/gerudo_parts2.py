import bpy, sys, json
from collections import defaultdict

argv = sys.argv[sys.argv.index("--") + 1:]
out_path = argv[0]

def welded_components(me):
    # canonical id per unique position (weld epsilon 1e-4)
    canon = {}
    cid = []
    for v in me.vertices:
        key = (round(v.co.x, 4), round(v.co.y, 4), round(v.co.z, 4))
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
    comps = defaultdict(list)
    for key, i in canon.items():
        comps[find(i)].append(key)
    parts = []
    for root, keys in comps.items():
        xs = [k[0] for k in keys]; ys = [k[1] for k in keys]; zs = [k[2] for k in keys]
        parts.append({"unique_verts": len(keys),
                      "x": [round(min(xs), 2), round(max(xs), 2)],
                      "y": [round(min(ys), 2), round(max(ys), 2)],
                      "z": [round(min(zs), 2), round(max(zs), 2)]})
    parts.sort(key=lambda p: -p["unique_verts"])
    return len(canon), parts

report = {}
for suffix in ("", ".002"):
    name = "Skin_Body__Mt_Skin" + suffix
    ob = bpy.data.objects.get(name)
    if not ob:
        report[name] = "NOT FOUND"; continue
    n_unique, parts = welded_components(ob.data)
    report[name] = {"raw_verts": len(ob.data.vertices), "unique_positions": n_unique,
                    "welded_components": len(parts), "parts": parts[:14]}

with open(out_path, "w") as f:
    json.dump(report, f, indent=1)
print("PARTS2 DONE", out_path)
