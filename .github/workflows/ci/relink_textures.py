# relink_textures.py — run INSIDE Blender on a WORKING COPY blend.
# Usage:
#   blender -b <source.blend> --python relink_textures.py -- \
#       <textures_dir> <working_copy.blend>
# External image paths in downloaded blends often point at the maker's
# machine. For every image datablock with a filepath whose file is
# missing, find a same-basename file under <textures_dir> (recursive)
# and repoint it. Packed images are left alone. The source blend is
# never saved; the relinked scene is saved as the working copy, which
# is what export_girl_standard.py then opens. Loud report: every
# relink and every still-missing image is printed; exit 3 if any
# referenced image is still missing (gate would fail on textures
# anyway — fail here with a clearer reason). No fallbacks, no
# invented textures.
import bpy
import os
import sys

argv = sys.argv[sys.argv.index("--") + 1:]
TEX_DIR, OUT_BLEND = argv[0], argv[1]

by_basename = {}
for dirpath, _dirs, files in os.walk(TEX_DIR):
    for name in files:
        by_basename.setdefault(name.lower(), os.path.join(dirpath, name))

missing = []
for img in bpy.data.images:
    if img.packed_file is not None:
        continue
    fp = img.filepath
    if not fp:
        continue
    abspath = bpy.path.abspath(fp)
    if os.path.exists(abspath):
        continue
    base = os.path.basename(fp.replace("\\", "/")).lower()
    hit = by_basename.get(base)
    if hit:
        img.filepath = hit
        try:
            img.reload()
        except Exception as exc:  # noqa: BLE001 - report, then gate decides
            print(f"RELINK reload failed {img.name}: {exc}")
        print(f"RELINK {img.name}: {fp} -> {hit}")
    else:
        missing.append((img.name, fp))
        print(f"MISSING {img.name}: {fp} (no {base} under {TEX_DIR})")

bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
print(f"working copy saved: {OUT_BLEND}")
if missing:
    print(f"FAIL: {len(missing)} referenced image(s) still missing")
    sys.exit(3)
print("all referenced images resolved")
