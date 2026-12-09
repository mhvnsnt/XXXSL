import bpy, sys

argv = sys.argv[sys.argv.index("--") + 1:]
mode = argv[0]
out_path = argv[1]

if mode == "gerudo":
    keep_cols = {"gerudo 1", "character1", "character1_rig", "character1_cs"}
    doomed = [ob for ob in bpy.data.objects
              if not any(c.name in keep_cols for c in ob.users_collection)]
elif mode == "lilith":
    doomed = [ob for ob in bpy.data.objects
              if any(c.name == "Clothes" for c in ob.users_collection)
              or ob.name in ("Lilith_Body_Futa", "body_Original")]
else:
    raise SystemExit("unknown mode")

print("deleting", len(doomed), "objects")
for ob in doomed:
    bpy.data.objects.remove(ob, do_unlink=True)
# purge orphans
for _ in range(3):
    bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath=out_path)
print("SLIM SAVED", out_path, "objects left:", len(bpy.data.objects))
