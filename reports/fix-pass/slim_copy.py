"""Make a slim working copy: keep only the listed objects (+armatures), delete the
rest, purge orphans, save. Geometry of kept objects is untouched.
Usage: blender -b <src.blend> --python slim_copy.py -- <keep.json> <out.blend>
keep.json: a JSON list of object names, or a fix config with a 'keep' key."""
import bpy, sys, json

argv = sys.argv[sys.argv.index('--') + 1:]
cfg = json.load(open(argv[0]))
keep = set(cfg['keep'] if isinstance(cfg, dict) else cfg)
out = argv[1]

for ob in list(bpy.data.objects):
    if ob.name in keep or ob.type == 'ARMATURE':
        continue
    bpy.data.objects.remove(ob, do_unlink=True)
# purge orphaned data blocks (meshes/materials/images of deleted objects)
for _ in range(3):
    bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath=out)
import os
print('SLIM_SAVED', out, os.path.getsize(out), 'objects left:', len(bpy.data.objects))
