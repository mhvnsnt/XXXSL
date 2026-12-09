import bpy, json, sys

out = {"file": bpy.data.filepath, "objects": [], "armatures": [], "collections": []}
for c in bpy.data.collections:
    out["collections"].append(c.name)
for ob in bpy.data.objects:
    d = {"name": ob.name, "type": ob.type}
    if ob.type == "MESH":
        d["verts"] = len(ob.data.vertices)
        d["polys"] = len(ob.data.polygons)
        d["materials"] = [m.name if m else None for m in ob.data.materials]
        sk = ob.data.shape_keys
        if sk:
            d["shape_keys"] = [kb.name for kb in sk.key_blocks]
        vg = [g.name for g in ob.vertex_groups]
        d["vertex_groups_count"] = len(vg)
    if ob.parent:
        d["parent"] = ob.parent.name
    mods = [m.type for m in ob.modifiers]
    if mods:
        d["modifiers"] = mods
    out["objects"].append(d)
    if ob.type == "ARMATURE":
        bones = [b.name for b in ob.data.bones]
        out["armatures"].append({"name": ob.name, "bone_count": len(bones),
                                 "bones_sample": bones[:40],
                                 "has_root": any(b.lower().startswith(("root", "hip", "pelvis")) for b in bones)})
out["actions"] = [a.name for a in bpy.data.actions]
out["images_count"] = len(bpy.data.images)
argv = sys.argv[sys.argv.index("--") + 1:]
with open(argv[0], "w") as f:
    json.dump(out, f, indent=1)
print("INSPECT_OK", argv[0])
