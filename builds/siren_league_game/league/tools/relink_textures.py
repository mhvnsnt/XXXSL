# relink_textures.py — repair a PREP COPY of a source blend whose image
# datablocks point at files that don't resolve on this machine (maker
# absolute paths like C:\Users\..., backslash relative paths like
# //textures\foo.png, or bare filenames). Every image whose file is
# missing gets searched BY BASENAME in the given texture directories;
# on a unique hit its filepath is rewritten to the found file. Images
# already resolving are left alone. The ORIGINAL blend is never the
# save target — the caller passes a new output path (source floor rule:
# originals read-only; the relink is recorded in the registry entry).
#
# Usage:
#   blender -b <source.blend> --python relink_textures.py -- \
#       <out.blend> <texdir1> [texdir2 ...]
# Prints a RELINK REPORT line per image and a final count. Exit code is
# always 0; unresolved images are reported, not hidden — the export
# gate will judge the result.
import bpy
import os
import sys

argv = sys.argv[sys.argv.index('--') + 1:]
OUT = argv[0]
TEXDIRS = argv[1:]

index = {}
for d in TEXDIRS:
    for root, _dirs, files in os.walk(d):
        for fn in files:
            index.setdefault(fn.lower(), []).append(os.path.join(root, fn))

fixed, already, missing, ambiguous = 0, 0, [], []
for img in bpy.data.images:
    if img.source != 'FILE':
        continue
    raw = img.filepath_raw or ''
    if raw and os.path.exists(bpy.path.abspath(raw)):
        already += 1
        continue
    base = raw.replace('\\', '/').rstrip('/').split('/')[-1] if raw else img.name
    hits = index.get(base.lower(), [])
    if len(hits) == 1:
        img.filepath = hits[0]
        print('RELINK %s -> %s' % (img.name, hits[0]))
        fixed += 1
    elif len(hits) > 1:
        ambiguous.append((img.name, base, len(hits)))
        print('RELINK AMBIGUOUS %s (%s): %d candidates' % (img.name, base, len(hits)))
    else:
        missing.append((img.name, base))
        print('RELINK MISSING %s (%s): not found in texture dirs' % (img.name, base))

print('RELINK REPORT: fixed %d, already-ok %d, missing %d, ambiguous %d'
      % (fixed, already, len(missing), len(ambiguous)))
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('SAVED prep copy:', OUT)
