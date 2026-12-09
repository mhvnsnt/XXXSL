# Repath images whose stored filepath does not resolve to the fallback texture
# dir (argv: dir), saving the blend in place. For UDIM patterns, existence is
# tested with tile 1001. Usage: blender -b <work.blend> --python repath.py -- <texdir>
import bpy, sys, os

texdir = sys.argv[sys.argv.index('--') + 1]
for im in bpy.data.images:
    fp = im.filepath
    if not fp:
        continue
    ap = bpy.path.abspath(fp)
    test = ap.replace('<UDIM>', '1001').replace('<UVTILE>', '1001')
    if os.path.exists(test):
        continue
    base = os.path.basename(ap)
    cand = os.path.join(texdir, base)
    ctest = cand.replace('<UDIM>', '1001').replace('<UVTILE>', '1001')
    if os.path.exists(ctest):
        im.filepath = cand
        print('REPATH', im.name, '->', cand)
    else:
        print('REPATH_MISS', im.name, 'stored:', ap)
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
print('REPATH_SAVED', bpy.data.filepath)
