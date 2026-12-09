import bpy, sys, json
from collections import defaultdict

argv = sys.argv[sys.argv.index("--") + 1:]
out_path = argv[0]

report = {}
for suffix in ("", ".001", ".002", ".003", ".004"):
    name = "Skin_Body__Mt_Skin" + suffix
    ob = bpy.data.objects.get(name)
    if not ob:
        report[name] = "NOT FOUND"; continue
    me = ob.data
    # union-find over edges
    parent = list(range(len(me.vertices)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb: parent[ra] = rb
    for e in me.edges:
        union(e.vertices[0], e.vertices[1])
    comps = defaultdict(list)
    for i, v in enumerate(me.vertices):
        comps[find(i)].append(v.co)
    parts = []
    for root, pts in comps.items():
        xs = [p.x for p in pts]; ys = [p.y for p in pts]; zs = [p.z for p in pts]
        parts.append({"verts": len(pts),
                      "x": [round(min(xs), 2), round(max(xs), 2)],
                      "y": [round(min(ys), 2), round(max(ys), 2)],
                      "z": [round(min(zs), 2), round(max(zs), 2)]})
    parts.sort(key=lambda p: -p["verts"])
    # evaluated (depsgraph) vert count
    deps = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(deps)
    report[name] = {"raw_verts": len(me.vertices), "evaluated_verts": len(ev.data.vertices),
                    "components": len(parts), "parts": parts}

with open(out_path, "w") as f:
    json.dump(report, f, indent=1)
print("PARTS DONE", out_path)
