"""Dump per-object visibility state from a .blend (no render).
Usage: blender -b <file.blend> --python vis_dump.py -- <out.json>
"""
import bpy, json, sys

argv = sys.argv[sys.argv.index("--") + 1:]
out_path = argv[0]

data = {"objects": [], "collections": []}
for col in bpy.data.collections:
    data["collections"].append({
        "name": col.name,
        "hide_viewport": col.hide_viewport,
        "hide_render": col.hide_render,
        "objects": [o.name for o in col.objects],
    })
for ob in bpy.data.objects:
    entry = {
        "name": ob.name,
        "type": ob.type,
        "hide_viewport": ob.hide_viewport,
        "hide_render": ob.hide_render,
        "hide_get": ob.hide_get() if hasattr(ob, "hide_get") else None,
        "collections": [c.name for c in ob.users_collection],
        "particles": len(ob.particle_systems) if ob.type == "MESH" else 0,
        "particle_names": [ps.name for ps in ob.particle_systems] if ob.type == "MESH" else [],
    }
    if ob.type == "MESH":
        entry["verts"] = len(ob.data.vertices)
        # evaluated visibility in view layer
        try:
            entry["visible_get"] = ob.visible_get()
        except Exception:
            pass
    data["objects"].append(entry)

with open(out_path, "w") as f:
    json.dump(data, f, indent=1)
print("VISDUMP DONE", out_path)
