import bpy, sys, json
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
out_path = argv[0]

GEN = ["lLabiumMajora1", "lLabiumMajora2", "rLabiumMajora1", "rLabiumMajora2", "Clitoris",
       "Right Small Labia1", "Right Small Labia 2", "Right Small Labia 3", "Right Small Labia 4",
       "Left Small Labia 1", "Left Small Labia 2", "Left Small Labia 3", "Left Small Labia 4",
       "Vagina", "lNipple", "rNipple", "lAreola", "rAreola"]

report = {}
for target in ("Lilith_Body_Fem", "Lilith_Body_Futa"):
    ob = bpy.data.objects.get(target)
    if not ob:
        report[target] = "NOT FOUND"; continue
    me = ob.data
    mw = ob.matrix_world
    groups = {}
    for name in GEN:
        vg = ob.vertex_groups.get(name)
        if not vg:
            groups[name] = "GROUP ABSENT"; continue
        idx = vg.index
        assigned = []
        for v in me.vertices:
            for g in v.groups:
                if g.group == idx and g.weight > 0.01:
                    assigned.append(mw @ v.co)
                    break
        if assigned:
            xs = [p.x for p in assigned]; ys = [p.y for p in assigned]; zs = [p.z for p in assigned]
            groups[name] = {"verts": len(assigned),
                            "bbox": {"x": [round(min(xs), 3), round(max(xs), 3)],
                                     "y": [round(min(ys), 3), round(max(ys), 3)],
                                     "z": [round(min(zs), 3), round(max(zs), 3)]}}
        else:
            groups[name] = {"verts": 0}
    report[target] = groups

with open(out_path, "w") as f:
    json.dump(report, f, indent=1)
print("VGROUPS DONE", out_path)
