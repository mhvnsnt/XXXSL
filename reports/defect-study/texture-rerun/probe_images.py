"""Probe image filepaths in a blend: name, raw filepath, packed?, resolves?"""
import bpy, os, sys

blend_dir = os.path.dirname(bpy.data.filepath)
n_ext = n_packed = n_ok = n_missing = 0
for img in bpy.data.images:
    if img.name == "Render Result":
        continue
    packed = img.packed_file is not None
    fp = img.filepath
    abspath = bpy.path.abspath(fp) if fp else ""
    exists = bool(abspath) and os.path.exists(abspath)
    if packed:
        n_packed += 1
    else:
        n_ext += 1
        if exists:
            n_ok += 1
        else:
            n_missing += 1
    print(f"IMG {img.name!r} filepath={fp!r} packed={packed} exists={exists}")
print(f"PROBE SUMMARY: external={n_ext} packed={n_packed} resolve_ok={n_ok} missing={n_missing}")
