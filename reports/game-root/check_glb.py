"""Parse a GLB's JSON chunk: joints, morph targets, meshes, animations.
Usage: python3 check_glb.py <file.glb> [more.glb ...]
"""
import json, struct, sys

def parse(path):
    with open(path, "rb") as f:
        data = f.read()
    assert data[:4] == b"glTF", "not a GLB"
    (length,) = struct.unpack_from("<I", data, 12)
    js = json.loads(data[20:20 + length])
    out = {"meshes": {}, "skins": {}, "animations": [a.get("name") for a in js.get("animations", [])]}
    total_targets = 0
    for m in js.get("meshes", []):
        t = 0
        for prim in m.get("primitives", []):
            t = max(t, len(prim.get("targets", [])))
        names = (m.get("extras") or {}).get("targetNames", [])
        out["meshes"][m.get("name", "?")] = {"morph_targets": t, "target_names": len(names)}
        total_targets += t
    for s in js.get("skins", []):
        out["skins"][s.get("name", "?")] = {"joints": len(s.get("joints", []))}
    out["total_morph_targets_max_per_mesh"] = total_targets
    out["nodes"] = len(js.get("nodes", []))
    out["images"] = len(js.get("images", []))
    return out

for p in sys.argv[1:]:
    print("==", p)
    print(json.dumps(parse(p), indent=1))
