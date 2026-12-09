# Delete-mode prep (Lane-A delete method): in a WORKING COPY, delete every
# object except armatures and the named keep meshes, then save in place.
# Usage: blender -b <work.blend> --python delete_prep.py -- <keep1> <keep2> ...
import bpy, sys

keep = set(sys.argv[sys.argv.index('--') + 1:])
n = 0
for ob in list(bpy.data.objects):
    if ob.type == 'ARMATURE' or ob.name in keep:
        ob.hide_viewport = False
        ob.hide_render = False
        continue
    bpy.data.objects.remove(ob, do_unlink=True)
    n += 1
print('DELETE_PREP removed', n, 'kept', [o.name for o in bpy.data.objects])
bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
print('DELETE_PREP_SAVED', bpy.data.filepath)
