import bpy, sys, json

KEYWORDS = ("labia", "clitoris", "hood", "vagina", "vulv", "anus", "genital", "gens")
report = {"armature_datablocks": [a.name for a in bpy.data.armatures],
          "all_objects": [o.name for o in bpy.data.objects],
          "meshes_datablocks": [], "driver_hits": [], "custom_prop_hits": []}

for me in bpy.data.meshes:
    keys = [kb.name for kb in me.shape_keys.key_blocks] if me.shape_keys else []
    report["meshes_datablocks"].append({"mesh": me.name, "verts": len(me.vertices),
                                        "users": me.users, "keys": keys})

def scan_driver_owner(owner_label, anim):
    if not anim or not anim.drivers:
        return
    for drv in anim.drivers:
        path = drv.data_path
        if any(k in path.lower() for k in KEYWORDS):
            targets = []
            for var in drv.driver.variables:
                for t in var.targets:
                    targets.append({"id": t.id.name if t.id else None, "path": t.data_path})
            report["driver_hits"].append({"owner": owner_label, "data_path": path,
                                          "expr": drv.driver.expression, "targets": targets})

for ob in bpy.data.objects:
    scan_driver_owner("object:" + ob.name, ob.animation_data)
    if ob.type == 'MESH' and ob.data.shape_keys:
        scan_driver_owner("shapekeys:" + ob.name, ob.data.shape_keys.animation_data)
    for key in ob.keys():
        if any(k in key.lower() for k in KEYWORDS):
            report["custom_prop_hits"].append({"owner": "object:" + ob.name, "prop": key})
    if ob.type == 'ARMATURE':
        for pb in ob.pose.bones:
            for key in pb.keys():
                if any(k in key.lower() for k in KEYWORDS):
                    report["custom_prop_hits"].append({"owner": "posebone:" + ob.name + "/" + pb.name, "prop": key})
        for key in ob.data.keys():
            if any(k in key.lower() for k in KEYWORDS):
                report["custom_prop_hits"].append({"owner": "armaturedata:" + ob.name, "prop": key})
# scene + world custom props too
for key in bpy.context.scene.keys():
    if any(k in key.lower() for k in KEYWORDS):
        report["custom_prop_hits"].append({"owner": "scene", "prop": key})

print("DRIVER REPORT", json.dumps(report, indent=1))
