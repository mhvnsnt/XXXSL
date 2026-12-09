"""Dump view-layer collection tree (exclude/hide) + scene membership + parents.
Usage: blender -b <file.blend> --python layer_dump.py -- <out.json>
"""
import bpy, json, sys

argv = sys.argv[sys.argv.index("--") + 1:]
out_path = argv[0]

def walk(lc, depth=0):
    return {
        "name": lc.name,
        "exclude": lc.exclude,
        "hide_viewport": lc.hide_viewport,
        "children": [walk(c, depth + 1) for c in lc.children],
    }

vl = bpy.context.view_layer
data = {
    "scene_objects": sorted(o.name for o in bpy.context.scene.objects),
    "layer_tree": walk(vl.layer_collection),
    "parents": {o.name: (o.parent.name if o.parent else None) for o in bpy.data.objects},
    "data_objects_count": len(bpy.data.objects),
}
with open(out_path, "w") as f:
    json.dump(data, f, indent=1)
print("LAYERDUMP DONE", out_path)
