import bpy
for im in bpy.data.images:
    print("IMG", im.name, "| packed:", bool(im.packed_file), "| path:", im.filepath[:120])
