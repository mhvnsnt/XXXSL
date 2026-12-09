import bpy, sys, json

report = []
for img in bpy.data.images:
    if img.name == "Render Result":
        continue
    report.append({
        "name": img.name,
        "source": img.source,
        "packed": img.packed_file is not None,
        "has_data": bool(img.has_data),
        "filepath": img.filepath,
        "size": list(img.size),
    })
print("IMAGE REPORT", json.dumps(report, indent=1))
print("TOTAL IMAGES", len(report), "packed:", sum(1 for r in report if r["packed"]))
