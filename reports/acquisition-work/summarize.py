import json, sys
d = json.load(open(sys.argv[1]))
print("collections:", d["collections"])
print("armatures:", [(a["name"], a["bone_count"]) for a in d["armatures"]])
print("actions:", d["actions"], "images:", d["images_count"])
for o in d["objects"]:
    n = o["name"]
    if n.startswith(("WGT-", "WGTS", "WGT_", "wgts")) or o["type"] != "MESH":
        continue
    sk = o.get("shape_keys")
    print(f"MESH {n} v={o['verts']} mats={o['materials']}" + (f" keys={sk}" if sk else ""))
