import bpy
from mathutils import Matrix

arm = bpy.data.objects["Lucia"]

def evaluated():
    bpy.context.view_layer.update()
    return {pb.name: (arm.matrix_world @ pb.matrix).copy() for pb in arm.pose.bones}

def rest_world():
    return {b.name: (arm.matrix_world @ b.matrix_local).copy() for b in arm.data.bones}

# 1) stored pose vs rest (constraints as-authored)
ev0 = evaluated()
rw = rest_world()
worst = []
for name, m in rw.items():
    d = (ev0[name].inverted() @ m)
    ang = d.to_quaternion().angle
    tr = (ev0[name].translation - m.translation).length
    worst.append((max(ang, tr), name, round(ang, 4), round(tr, 4)))
worst.sort(reverse=True)
print("STORED POSE vs REST (top deviations, angle rad / trans m):")
for w in worst[:12]:
    print("  ", w)

# 2) clear pose, constraints ON vs OFF
for pb in arm.pose.bones:
    pb.matrix_basis = Matrix.Identity(4)
bpy.context.view_layer.update()
ev_on = evaluated()
saved = []
for pb in arm.pose.bones:
    for c in pb.constraints:
        saved.append((pb.name, c.name, c.mute))
        c.mute = True
bpy.context.view_layer.update()
ev_off = evaluated()
diffs = []
for name in rw:
    d = ev_on[name].inverted() @ ev_off[name]
    ang = d.to_quaternion().angle
    tr = (ev_on[name].translation - ev_off[name].translation).length
    diffs.append((max(ang, tr), name, round(ang, 4), round(tr, 4)))
diffs.sort(reverse=True)
print("CONSTRAINTS ON vs OFF at cleared pose (top deviations):")
for w in diffs[:15]:
    print("  ", w)
print("bones with deviation > 0.01:", sum(1 for w in diffs if w[0] > 0.01), "of", len(diffs))
# constraint targets for the bones we care about
for pb in arm.pose.bones:
    if pb.name in ("hip", "DEF-spine", "DEF-chest", "DEF-chest-1", "clavicle.L", "neck", "neck-1", "head", "upper_arm.L", "thigh.L"):
        for c in pb.constraints:
            print("CONS", pb.name, c.type, "->", getattr(c, 'subtarget', ''), "mute=", c.mute)
