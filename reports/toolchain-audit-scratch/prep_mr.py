import bpy
keep_cols = {"T7 Master Raven Body", "T7 Master Raven Rig"}
keep_names = {"T7 Master Raven Hair - Main Hair - Brown Dreads"}
doomed = []
for ob in bpy.data.objects:
    if ob.name in keep_names:
        continue
    if any(c.name in keep_cols for c in ob.users_collection):
        continue
    if ob.type == 'ARMATURE':
        continue
    doomed.append(ob)
print("deleting", len(doomed))
for ob in doomed:
    bpy.data.objects.remove(ob, do_unlink=True)
for _ in range(3):
    bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath="/home/hatch/workspace/xxxsl-wiring/audit-scratch/mr_slim.blend")
print("MR SLIM SAVED objects left:", len(bpy.data.objects))
