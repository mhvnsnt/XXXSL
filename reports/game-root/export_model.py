"""Export one intake .blend to game-ready GLB on a COPY, with a before-sheet.
Usage: blender -b <src.blend> --python export_model.py -- <out.glb> <before.json>
Never writes to the source file. Uses Blender's official glTF 2.0 exporter.
"""
import bpy, json, sys, os

argv = sys.argv[sys.argv.index("--") + 1:]
out_glb, before_path = argv[0], argv[1]

def sheet():
    data = {"meshes": {}, "armatures": {}, "objects_total": 0}
    total_keys = 0
    for ob in bpy.data.objects:
        data["objects_total"] += 1
        if ob.type == "MESH":
            nkeys = 0
            if ob.data.shape_keys and ob.data.shape_keys.key_blocks:
                nkeys = len(ob.data.shape_keys.key_blocks)
            total_keys += nkeys
            data["meshes"][ob.name] = {
                "verts": len(ob.data.vertices),
                "shape_keys": nkeys,
                "materials": [m.name if m else None for m in ob.data.materials],
            }
        elif ob.type == "ARMATURE":
            data["armatures"][ob.name] = {"bones": len(ob.data.bones),
                                          "bone_names": sorted(b.name for b in ob.data.bones)}
    data["total_shape_keys"] = total_keys
    return data

before = sheet()
with open(before_path, "w") as f:
    json.dump(before, f, indent=1)

# Select everything for export (exporter exports the whole scene by default,
# but be explicit and deterministic).
bpy.ops.object.select_all(action="SELECT")

os.makedirs(os.path.dirname(out_glb), exist_ok=True)
bpy.ops.export_scene.gltf(
    filepath=out_glb,
    export_format="GLB",
    export_morph=True,
    export_morph_normal=True,
    export_skins=True,
    export_animations=False,
    export_apply=False,
    export_extras=True,
    export_yup=True,
)
print("EXPORTED", out_glb, os.path.getsize(out_glb))
